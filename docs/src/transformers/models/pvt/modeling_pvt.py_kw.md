# Keywords: modeling_pvt.py

**File**: `src/transformers/models/pvt/modeling_pvt.py`
**Keywords extracted**: 138

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_pvt.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...ons import ACT2FN from ...modeling_outputs import BaseModelOutput, ImageClassifierOutput from ...modeling_utils imp...

[View in documentation](modeling_pvt.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_pvt.py_docs.md)

### `ConvNext`

Occurrences: 1

Context: ....convnext.modeling_convnext.ConvNextDropPath with ConvNext->Pvt class PvtDropPath(nn.Module):     """Drop pa...

[View in documentation](modeling_pvt.py_docs.md)

### `ConvNextDropPath`

Occurrences: 1

Context: ...om transformers.models.convnext.modeling_convnext.ConvNextDropPath with ConvNext->Pvt class PvtDropPath(nn.Module): ...

[View in documentation](modeling_pvt.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...orward(         self,         pixel_values: torch.FloatTensor,         output_attentions: Optional[bool] = Fals...

[View in documentation](modeling_pvt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... Ding Liang, Tong Lu, Ping Luo, Ling Shao and The HuggingFace Inc. team. # All rights reserved. # # Licensed un...

[View in documentation](modeling_pvt.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, ImageClassifierOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_pvt.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...nal hidden state of     the [CLS] token) e.g. for ImageNet.     """ ) class PvtForImageClassification(PvtPre...

[View in documentation](modeling_pvt.py_docs.md)

### `Iterable`

Occurrences: 5

Context: ...llections import math from collections.abc import Iterable from typing import Optional, Union  import torch ...

[View in documentation](modeling_pvt.py_docs.md)

### `LayerNorm`

Occurrences: 6

Context: ..., stride=patch_size)         self.layer_norm = nn.LayerNorm(hidden_size, eps=config.layer_norm_eps)         s...

[View in documentation](modeling_pvt.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...ifierOutput]:         r"""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):          ...

[View in documentation](modeling_pvt.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...             )         self.patch_embeddings = nn.ModuleList(embeddings)          # Transformer blocks        ...

[View in documentation](modeling_pvt.py_docs.md)

### `Optional`

Occurrences: 15

Context: ...ollections.abc import Iterable from typing import Optional, Union  import torch import torch.nn.functional a...

[View in documentation](modeling_pvt.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ageClassifierOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_pvt.py_docs.md)

### `PvtAttention`

Occurrences: 2

Context: ... (context_layer,)          return outputs   class PvtAttention(nn.Module):     def __init__(         self, confi...

[View in documentation](modeling_pvt.py_docs.md)

### `PvtConfig`

Occurrences: 11

Context: ...docstring, logging from .configuration_pvt import PvtConfig   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_pvt.py_docs.md)

### `PvtDropPath`

Occurrences: 2

Context: ...onvnext.ConvNextDropPath with ConvNext->Pvt class PvtDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_pvt.py_docs.md)

### `PvtEfficientSelfAttention`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class PvtEfficientSelfAttention(nn.Module):     """Efficient self-attention mecha...

[View in documentation](modeling_pvt.py_docs.md)

### `PvtEncoder`

Occurrences: 2

Context: ...utput,) + outputs          return outputs   class PvtEncoder(nn.Module):     def __init__(self, config: PvtCon...

[View in documentation](modeling_pvt.py_docs.md)

### `PvtFFN`

Occurrences: 2

Context: ... if we output them         return outputs   class PvtFFN(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_pvt.py_docs.md)

### `PvtForImageClassification`

Occurrences: 2

Context: ...e [CLS] token) e.g. for ImageNet.     """ ) class PvtForImageClassification(PvtPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_pvt.py_docs.md)

### `PvtLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class PvtLayer(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_pvt.py_docs.md)

### `PvtModel`

Occurrences: 3

Context: ...token, mean=0.0, std=std)   @auto_docstring class PvtModel(PvtPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_pvt.py_docs.md)

### `PvtPatchEmbeddings`

Occurrences: 3

Context: ...str:         return f"p={self.drop_prob}"   class PvtPatchEmbeddings(nn.Module):     """     This class turns `pixel_v...

[View in documentation](modeling_pvt.py_docs.md)

### `PvtPreTrainedModel`

Occurrences: 4

Context: ...elf_attentions,         )   @auto_docstring class PvtPreTrainedModel(PreTrainedModel):     config: PvtConfig     base_...

[View in documentation](modeling_pvt.py_docs.md)

### `PvtSelfOutput`

Occurrences: 2

Context: ...         return embeddings, height, width   class PvtSelfOutput(nn.Module):     def __init__(self, config: PvtCon...

[View in documentation](modeling_pvt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch PVT model."""  import collections import math fro...

[View in documentation](modeling_pvt.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ..._channels != self.num_channels:             raise ValueError(                 "Make sure that the channel dime...

[View in documentation](modeling_pvt.py_docs.md)

### `__init__`

Occurrences: 20

Context: ...ied in main path of residual blocks)."""      def __init__(self, drop_prob: Optional[float] = None) -> None:...

[View in documentation](modeling_pvt.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ..._split_modules = []      @torch.no_grad()     def _init_weights(self, module: nn.Module) -> None:         """Init...

[View in documentation](modeling_pvt.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...den_size / self.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_pvt.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...,     ) -> Union[tuple, BaseModelOutput]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_pvt.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          batc...

[View in documentation](modeling_pvt.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...um_attention_heads})"             )          self.attention_head_size = int(self.hidden_size / self.num_attention_heads...

[View in documentation](modeling_pvt.py_docs.md)

### `attention_output`

Occurrences: 6

Context: ...tates, height, width, output_attentions)          attention_output = self.output(self_outputs[0])         outputs = ...

[View in documentation](modeling_pvt.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_pvt.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...v_bias)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)          self.sequences_reduction_ratio = sequen...

[View in documentation](modeling_pvt.py_docs.md)

### `attention_scores`

Occurrences: 4

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_pvt.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_pvt import PvtConfig...

[View in documentation](modeling_pvt.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...Model(PreTrainedModel):     config: PvtConfig     base_model_prefix = "pvt"     main_input_name = "pixel_values"     ...

[View in documentation](modeling_pvt.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...""     This class turns `pixel_values` of shape `(batch_size, num_channels, height, width)` into the initial  ...

[View in documentation](modeling_pvt.py_docs.md)

### `block_layer`

Occurrences: 2

Context: ...= pixel_values         for idx, (embedding_layer, block_layer) in enumerate(zip(self.patch_embeddings, self.blo...

[View in documentation](modeling_pvt.py_docs.md)

### `cls_token`

Occurrences: 11

Context: ..._channels: int,         hidden_size: int,         cls_token: bool = False,     ):         super().__init__() ...

[View in documentation](modeling_pvt.py_docs.md)

### `collections`

Occurrences: 4

Context: ...der the License. """PyTorch PVT model."""  import collections import math from collections.abc import Iterable ...

[View in documentation](modeling_pvt.py_docs.md)

### `collections.abc`

Occurrences: 3

Context: ...VT model."""  import collections import math from collections.abc import Iterable from typing import Optional, Unio...

[View in documentation](modeling_pvt.py_docs.md)

### `configuration_pvt`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_pvt import PvtConfig   logger = logging.get_logger(__...

[View in documentation](modeling_pvt.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_pvt.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     Pvt Model transformer with an image class...

[View in documentation](modeling_pvt.py_docs.md)

### `drop_path`

Occurrences: 10

Context: ...opied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_pvt.py_docs.md)

### `drop_path_decays`

Occurrences: 2

Context: ...ig          # stochastic depth decay rule         drop_path_decays = torch.linspace(0, config.drop_path_rate, sum(co...

[View in documentation](modeling_pvt.py_docs.md)

### `drop_path_rate`

Occurrences: 1

Context: ...      drop_path_decays = torch.linspace(0, config.drop_path_rate, sum(config.depths), device="cpu").tolist()      ...

[View in documentation](modeling_pvt.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...beit.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_pvt.py_docs.md)

### `embedding_layer`

Occurrences: 2

Context: ...   hidden_states = pixel_values         for idx, (embedding_layer, block_layer) in enumerate(zip(self.patch_embeddi...

[View in documentation](modeling_pvt.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...ot None else self.config.use_return_dict          encoder_outputs = self.encoder(             pixel_values=pixel_va...

[View in documentation](modeling_pvt.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_pvt.py_docs.md)

### `forward`

Occurrences: 10

Context: ...t__()         self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_pvt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...iguration_pvt import PvtConfig   logger = logging.get_logger(__name__)   # Copied from transformers.models.bei...

[View in documentation](modeling_pvt.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...es, hidden_features)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_pvt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...m_eps)         self.dropout = nn.Dropout(p=config.hidden_dropout_prob)      def interpolate_pos_encoding(self, embeddin...

[View in documentation](modeling_pvt.py_docs.md)

### `hidden_features`

Occurrences: 4

Context: ...fig: PvtConfig,         in_features: int,         hidden_features: Optional[int] = None,         out_features: Opti...

[View in documentation](modeling_pvt.py_docs.md)

### `hidden_size`

Occurrences: 35

Context: ...ch embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a     Transformer.     """   ...

[View in documentation](modeling_pvt.py_docs.md)

### `hidden_sizes`

Occurrences: 5

Context: ...hannels=config.num_channels if i == 0 else config.hidden_sizes[i - 1],                     hidden_size=config.hi...

[View in documentation](modeling_pvt.py_docs.md)

### `hidden_states`

Occurrences: 66

Context: ...self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         return dr...

[View in documentation](modeling_pvt.py_docs.md)

### `image_size`

Occurrences: 15

Context: ...         self,         config: PvtConfig,         image_size: Union[int, Iterable[int]],         patch_size: U...

[View in documentation](modeling_pvt.py_docs.md)

### `in_features`

Occurrences: 4

Context: ...         self,         config: PvtConfig,         in_features: int,         hidden_features: Optional[int] = No...

[View in documentation](modeling_pvt.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...tional as F from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_pvt.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...itialize the weights"""         std = self.config.initializer_range         if isinstance(module, (nn.Linear, nn.Conv...

[View in documentation](modeling_pvt.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ... = "pvt"     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_modules = []      @torch....

[View in documentation](modeling_pvt.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_pvt.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 3

Context: ...nn.Dropout(p=config.hidden_dropout_prob)      def interpolate_pos_encoding(self, embeddings: torch.Tensor, height: int, widt...

[View in documentation](modeling_pvt.py_docs.md)

### `interpolated_embeddings`

Occurrences: 4

Context: ...1, height, width, -1).permute(0, 3, 1, 2)         interpolated_embeddings = F.interpolate(embeddings, size=(height, width),...

[View in documentation](modeling_pvt.py_docs.md)

### `is_tracing`

Occurrences: 1

Context: ...for dynamic input shapes         if not torch.jit.is_tracing() and num_patches == self.config.image_size * sel...

[View in documentation](modeling_pvt.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_pvt.py_docs.md)

### `kernel_size`

Occurrences: 2

Context: ...projection = nn.Conv2d(num_channels, hidden_size, kernel_size=stride, stride=patch_size)         self.layer_nor...

[View in documentation](modeling_pvt.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ..._states = self.layer_norm(hidden_states)          key_layer = self.transpose_for_scores(self.key(hidden_state...

[View in documentation](modeling_pvt.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_pvt.py_docs.md)

### `layer_norm`

Occurrences: 6

Context: ...rnel_size=stride, stride=patch_size)         self.layer_norm = nn.LayerNorm(hidden_size, eps=config.layer_norm...

[View in documentation](modeling_pvt.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...layer_norm = nn.LayerNorm(hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(p=config.hidde...

[View in documentation](modeling_pvt.py_docs.md)

### `layer_output`

Occurrences: 2

Context: ...  mlp_output = self.drop_path(mlp_output)         layer_output = hidden_states + mlp_output          outputs = (...

[View in documentation](modeling_pvt.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...        for block in block_layer:                 layer_outputs = block(hidden_states, height, width, output_atte...

[View in documentation](modeling_pvt.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_pvt.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...nfig: PvtConfig     base_model_prefix = "pvt"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_pvt.py_docs.md)

### `math`

Occurrences: 2

Context: ..."PyTorch PVT model."""  import collections import math from collections.abc import Iterable from typing ...

[View in documentation](modeling_pvt.py_docs.md)

### `mlp_hidden_size`

Occurrences: 2

Context: ...m(hidden_size, eps=config.layer_norm_eps)         mlp_hidden_size = int(hidden_size * mlp_ratio)         self.mlp =...

[View in documentation](modeling_pvt.py_docs.md)

### `mlp_output`

Occurrences: 4

Context: ...tates = attention_output + hidden_states          mlp_output = self.mlp(self.layer_norm_2(hidden_states))     ...

[View in documentation](modeling_pvt.py_docs.md)

### `mlp_ratio`

Occurrences: 3

Context: ...        sequences_reduction_ratio: float,         mlp_ratio: float,     ):         super().__init__()        ...

[View in documentation](modeling_pvt.py_docs.md)

### `mlp_ratios`

Occurrences: 1

Context: ...tios[i],                         mlp_ratio=config.mlp_ratios[i],                     )                 )      ...

[View in documentation](modeling_pvt.py_docs.md)

### `modeling_beit`

Occurrences: 1

Context: ..._name__)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop...

[View in documentation](modeling_pvt.py_docs.md)

### `modeling_convnext`

Occurrences: 1

Context: ...tput   # Copied from transformers.models.convnext.modeling_convnext.ConvNextDropPath with ConvNext->Pvt class PvtDrop...

[View in documentation](modeling_pvt.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_outputs import BaseModelOutput, ImageClassifierOutput fro...

[View in documentation](modeling_pvt.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...rt BaseModelOutput, ImageClassifierOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_pvt.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_pvt.py_docs.md)

### `new_shape`

Occurrences: 2

Context: ...elf, hidden_states: int) -> torch.Tensor:         new_shape = hidden_states.size()[:-1] + (self.num_attention...

[View in documentation](modeling_pvt.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ... = "image"     _no_split_modules = []      @torch.no_grad()     def _init_weights(self, module: nn.Module) ...

[View in documentation](modeling_pvt.py_docs.md)

### `num_attention_heads`

Occurrences: 16

Context: ...       self, config: PvtConfig, hidden_size: int, num_attention_heads: int, sequences_reduction_ratio: float     ):    ...

[View in documentation](modeling_pvt.py_docs.md)

### `num_blocks`

Occurrences: 2

Context: ...       batch_size = pixel_values.shape[0]         num_blocks = len(self.block)         hidden_states = pixel_v...

[View in documentation](modeling_pvt.py_docs.md)

### `num_channels`

Occurrences: 15

Context: ...class turns `pixel_values` of shape `(batch_size, num_channels, height, width)` into the initial     `hidden_sta...

[View in documentation](modeling_pvt.py_docs.md)

### `num_encoder_blocks`

Occurrences: 3

Context: ...   embeddings = []          for i in range(config.num_encoder_blocks):             embeddings.append(                 ...

[View in documentation](modeling_pvt.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...e:         super().__init__(config)          self.num_labels = config.num_labels         self.pvt = PvtModel(c...

[View in documentation](modeling_pvt.py_docs.md)

### `num_patches`

Occurrences: 7

Context: ...c.Iterable) else (patch_size, patch_size)         num_patches = (image_size[1] // patch_size[1]) * (image_size[...

[View in documentation](modeling_pvt.py_docs.md)

### `out_features`

Occurrences: 5

Context: ...   hidden_features: Optional[int] = None,         out_features: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_pvt.py_docs.md)

### `output_attentions`

Occurrences: 21

Context: ...         height: int,         width: int,         output_attentions: bool = False,     ) -> tuple[torch.Tensor]:     ...

[View in documentation](modeling_pvt.py_docs.md)

### `output_hidden_states`

Occurrences: 14

Context: ...utput_attentions: Optional[bool] = False,         output_hidden_states: Optional[bool] = False,         return_dict: Opt...

[View in documentation](modeling_pvt.py_docs.md)

### `patch_embed`

Occurrences: 5

Context: ... set in the configuration."             )         patch_embed = self.projection(pixel_values)         *_, heigh...

[View in documentation](modeling_pvt.py_docs.md)

### `patch_embeddings`

Occurrences: 2

Context: ...- 1,                 )             )         self.patch_embeddings = nn.ModuleList(embeddings)          # Transforme...

[View in documentation](modeling_pvt.py_docs.md)

### `patch_size`

Occurrences: 12

Context: ...   image_size: Union[int, Iterable[int]],         patch_size: Union[int, Iterable[int]],         stride: int, ...

[View in documentation](modeling_pvt.py_docs.md)

### `patch_sizes`

Occurrences: 1

Context: ...* (i + 1)),                     patch_size=config.patch_sizes[i],                     stride=config.strides[i],...

[View in documentation](modeling_pvt.py_docs.md)

### `pixel_values`

Occurrences: 14

Context: ...eddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channels, height, wid...

[View in documentation](modeling_pvt.py_docs.md)

### `position_embeddings`

Occurrences: 11

Context: ...     self.num_patches = num_patches          self.position_embeddings = nn.Parameter(             torch.randn(1, num_pa...

[View in documentation](modeling_pvt.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_pvt.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ...self.hidden_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(self.hidden_size, s...

[View in documentation](modeling_pvt.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...ol = False,     ) -> tuple[torch.Tensor]:         query_layer = self.transpose_for_scores(self.query(hidden_sta...

[View in documentation](modeling_pvt.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_pvt.py_docs.md)

### `return_dict`

Occurrences: 16

Context: ...ut_hidden_states: Optional[bool] = False,         return_dict: Optional[bool] = True,     ) -> Union[tuple, Bas...

[View in documentation](modeling_pvt.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...h: int, output_attentions: bool = False):         self_attention_outputs = self.attention(             hidden_states=self....

[View in documentation](modeling_pvt.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...ool = False     ) -> tuple[torch.Tensor]:         self_outputs = self.self(hidden_states, height, width, output_...

[View in documentation](modeling_pvt.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...nces_reduction_ratio > 1:             batch_size, seq_len, num_channels = hidden_states.shape             #...

[View in documentation](modeling_pvt.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ...states` (patch embeddings) of shape `(batch_size, seq_length, hidden_size)` to be consumed by a     Transforme...

[View in documentation](modeling_pvt.py_docs.md)

### `sequence_output`

Occurrences: 5

Context: ...       return_dict=return_dict,         )         sequence_output = encoder_outputs[0]          if not return_dict:...

[View in documentation](modeling_pvt.py_docs.md)

### `sequence_reduction`

Occurrences: 2

Context: ...f sequences_reduction_ratio > 1:             self.sequence_reduction = nn.Conv2d(                 hidden_size, hidden_...

[View in documentation](modeling_pvt.py_docs.md)

### `sequence_reduction_ratios`

Occurrences: 1

Context: ...                 sequences_reduction_ratio=config.sequence_reduction_ratios[i],                         mlp_ratio=config.mlp_...

[View in documentation](modeling_pvt.py_docs.md)

### `sequences_reduction_ratio`

Occurrences: 14

Context: ...nfig, hidden_size: int, num_attention_heads: int, sequences_reduction_ratio: float     ):         super().__init__()         ...

[View in documentation](modeling_pvt.py_docs.md)

### `torch`

Occurrences: 36

Context: ...erable from typing import Optional, Union  import torch import torch.nn.functional as F from torch import...

[View in documentation](modeling_pvt.py_docs.md)

### `torch.nn.functional`

Occurrences: 1

Context: ...yping import Optional, Union  import torch import torch.nn.functional as F from torch import nn  from ... import initia...

[View in documentation](modeling_pvt.py_docs.md)

### `transformers.models.beit.modeling_beit.drop_path`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_pvt.py_docs.md)

### `transformers.models.convnext.modeling_convnext.ConvNextDropPath`

Occurrences: 1

Context: ...* random_tensor     return output   # Copied from transformers.models.convnext.modeling_convnext.ConvNextDropPath with ConvNext->Pvt class PvtDropPath(nn.Module): ...

[View in documentation](modeling_pvt.py_docs.md)

### `transpose_for_scores`

Occurrences: 4

Context: ...(hidden_size, eps=config.layer_norm_eps)      def transpose_for_scores(self, hidden_states: int) -> torch.Tensor:       ...

[View in documentation](modeling_pvt.py_docs.md)

### `trunc_normal_`

Occurrences: 3

Context: ...module, (nn.Linear, nn.Conv2d)):             init.trunc_normal_(module.weight, mean=0.0, std=std)             if ...

[View in documentation](modeling_pvt.py_docs.md)

### `turns`

Occurrences: 1

Context: ...atchEmbeddings(nn.Module):     """     This class turns `pixel_values` of shape `(batch_size, num_channel...

[View in documentation](modeling_pvt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Iterable from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_pvt.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          encoder_outputs = self.encoder(         ...

[View in documentation](modeling_pvt.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...spose_for_scores(self.key(hidden_states))         value_layer = self.transpose_for_scores(self.value(hidden_sta...

[View in documentation](modeling_pvt.py_docs.md)

