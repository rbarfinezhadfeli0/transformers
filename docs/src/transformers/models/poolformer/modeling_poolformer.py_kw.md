# Keywords: modeling_poolformer.py

**File**: `src/transformers/models/poolformer/modeling_poolformer.py`
**Keywords extracted**: 100

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_poolformer.py_docs.md)

### `BaseModelOutputWithNoAttention`

Occurrences: 4

Context: ...ons import ACT2FN from ...modeling_outputs import BaseModelOutputWithNoAttention, ImageClassifierOutputWithNoAttention from ...mod...

[View in documentation](modeling_poolformer.py_docs.md)

### `BeitDropPath`

Occurrences: 1

Context: ...opied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->PoolFormer class PoolFormerDropPath(nn...

[View in documentation](modeling_poolformer.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_poolformer.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...       self,         pixel_values: Optional[torch.FloatTensor] = None,         output_hidden_states: Optional[b...

[View in documentation](modeling_poolformer.py_docs.md)

### `GroupNorm`

Occurrences: 1

Context: ... return embeddings   class PoolFormerGroupNorm(nn.GroupNorm):     """     Group Normalization with 1 group. I...

[View in documentation](modeling_poolformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... coding=utf-8 # Copyright 2022 Sea AI Lab and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_poolformer.py_docs.md)

### `ImageClassifierOutputWithNoAttention`

Occurrences: 3

Context: ...ng_outputs import BaseModelOutputWithNoAttention, ImageClassifierOutputWithNoAttention from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_poolformer.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...oatTensor] = None,         labels: Optional[torch.LongTensor] = None,         output_hidden_states: Optional[b...

[View in documentation](modeling_poolformer.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...             )         self.patch_embeddings = nn.ModuleList(embeddings)          # Transformer blocks        ...

[View in documentation](modeling_poolformer.py_docs.md)

### `Optional`

Occurrences: 9

Context: ...el."""  import collections.abc from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_poolformer.py_docs.md)

### `PoolFormer`

Occurrences: 3

Context: ...s and # limitations under the License. """PyTorch PoolFormer model."""  import collections.abc from typing imp...

[View in documentation](modeling_poolformer.py_docs.md)

### `PoolFormerBlock`

Occurrences: 1

Context: ...Layer(nn.Module):     """This corresponds to the 'PoolFormerBlock' class in the original implementation."""      de...

[View in documentation](modeling_poolformer.py_docs.md)

### `PoolFormerConfig`

Occurrences: 2

Context: ...ng, logging from .configuration_poolformer import PoolFormerConfig   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_poolformer.py_docs.md)

### `PoolFormerDropPath`

Occurrences: 3

Context: ...ing_beit.BeitDropPath with Beit->PoolFormer class PoolFormerDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_poolformer.py_docs.md)

### `PoolFormerEmbeddings`

Occurrences: 2

Context: ...str:         return f"p={self.drop_prob}"   class PoolFormerEmbeddings(nn.Module):     """     Construct Patch Embedding...

[View in documentation](modeling_poolformer.py_docs.md)

### `PoolFormerEncoder`

Occurrences: 2

Context: ...ut,) + outputs             return outputs   class PoolFormerEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_poolformer.py_docs.md)

### `PoolFormerFinalPooler`

Occurrences: 1

Context: ...=encoder_outputs.hidden_states,         )   class PoolFormerFinalPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_poolformer.py_docs.md)

### `PoolFormerForImageClassification`

Occurrences: 2

Context: ... image classification head on top     """ ) class PoolFormerForImageClassification(PoolFormerPreTrainedModel):     def __init__(self...

[View in documentation](modeling_poolformer.py_docs.md)

### `PoolFormerGroupNorm`

Occurrences: 4

Context: ...orm(embeddings)         return embeddings   class PoolFormerGroupNorm(nn.GroupNorm):     """     Group Normalization wi...

[View in documentation](modeling_poolformer.py_docs.md)

### `PoolFormerLayer`

Occurrences: 4

Context: ...den_states)          return hidden_states   class PoolFormerLayer(nn.Module):     """This corresponds to the 'PoolF...

[View in documentation](modeling_poolformer.py_docs.md)

### `PoolFormerModel`

Occurrences: 3

Context: ...g.layer_scale_init_value)   @auto_docstring class PoolFormerModel(PoolFormerPreTrainedModel):     def __init__(self...

[View in documentation](modeling_poolformer.py_docs.md)

### `PoolFormerOutput`

Occurrences: 3

Context: ... self.pool(hidden_states) - hidden_states   class PoolFormerOutput(nn.Module):     def __init__(self, config, dropou...

[View in documentation](modeling_poolformer.py_docs.md)

### `PoolFormerPooling`

Occurrences: 2

Context: ...per().__init__(1, num_channels, **kwargs)   class PoolFormerPooling(nn.Module):     def __init__(self, pool_size):   ...

[View in documentation](modeling_poolformer.py_docs.md)

### `PoolFormerPreTrainedModel`

Occurrences: 4

Context: ...states=all_hidden_states)   @auto_docstring class PoolFormerPreTrainedModel(PreTrainedModel):     config: PoolFormerConfig   ...

[View in documentation](modeling_poolformer.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tputWithNoAttention from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_poolformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch PoolFormer model."""  import collections.abc from...

[View in documentation](modeling_poolformer.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...       if pixel_values is None:             raise ValueError("You have to specify pixel_values")          enco...

[View in documentation](modeling_poolformer.py_docs.md)

### `__init__`

Occurrences: 20

Context: ...ied in main path of residual blocks)."""      def __init__(self, drop_prob: Optional[float] = None) -> None:...

[View in documentation](modeling_poolformer.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...["PoolFormerLayer"]      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_poolformer.py_docs.md)

### `act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_poolformer.py_docs.md)

### `after_norm`

Occurrences: 3

Context: ... = PoolFormerGroupNorm(num_channels)         self.after_norm = PoolFormerGroupNorm(num_channels)          # Us...

[View in documentation](modeling_poolformer.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...t_hidden_states=False, return_dict=True):         all_hidden_states = () if output_hidden_states else None          h...

[View in documentation](modeling_poolformer.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_poolformer import Po...

[View in documentation](modeling_poolformer.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...reTrainedModel):     config: PoolFormerConfig     base_model_prefix = "poolformer"     main_input_name = "pixel_value...

[View in documentation](modeling_poolformer.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ..."""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):             Labels for computing...

[View in documentation](modeling_poolformer.py_docs.md)

### `before_norm`

Occurrences: 3

Context: ...ath, hidden_size, intermediate_size)         self.before_norm = PoolFormerGroupNorm(num_channels)         self....

[View in documentation](modeling_poolformer.py_docs.md)

### `block_layer`

Occurrences: 2

Context: ...dings, self.block)):             embedding_layer, block_layer = layers             # Get patch embeddings from ...

[View in documentation](modeling_poolformer.py_docs.md)

### `collections.abc`

Occurrences: 4

Context: ... License. """PyTorch PoolFormer model."""  import collections.abc from typing import Optional, Union  import torch ...

[View in documentation](modeling_poolformer.py_docs.md)

### `configuration_poolformer`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_poolformer import PoolFormerConfig   logger = logging.get_lo...

[View in documentation](modeling_poolformer.py_docs.md)

### `count_include_pad`

Occurrences: 1

Context: ...ol2d(pool_size, stride=1, padding=pool_size // 2, count_include_pad=False)      def forward(self, hidden_states):    ...

[View in documentation](modeling_poolformer.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...tes)         return output   @auto_docstring(     custom_intro="""     PoolFormer Model transformer with an imag...

[View in documentation](modeling_poolformer.py_docs.md)

### `drop_path`

Occurrences: 13

Context: ...opied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_poolformer.py_docs.md)

### `drop_path_rate`

Occurrences: 1

Context: ...dpr = [x.item() for x in torch.linspace(0, config.drop_path_rate, sum(config.depths), device="cpu")]          # pa...

[View in documentation](modeling_poolformer.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...beit.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_poolformer.py_docs.md)

### `dropout_prob`

Occurrences: 2

Context: ...Output(nn.Module):     def __init__(self, config, dropout_prob, hidden_size, intermediate_size):         super()...

[View in documentation](modeling_poolformer.py_docs.md)

### `embedding_layer`

Occurrences: 2

Context: ...(self.patch_embeddings, self.block)):             embedding_layer, block_layer = layers             # Get patch emb...

[View in documentation](modeling_poolformer.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...rror("You have to specify pixel_values")          encoder_outputs = self.encoder(             pixel_values,        ...

[View in documentation](modeling_poolformer.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_poolformer.py_docs.md)

### `forward`

Occurrences: 9

Context: ...t__()         self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_poolformer.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.patch_embed...

[View in documentation](modeling_poolformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...former import PoolFormerConfig   logger = logging.get_logger(__name__)   # Copied from transformers.models.bei...

[View in documentation](modeling_poolformer.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...opPath(dropout_prob)         if isinstance(config.hidden_act, str):             self.act_fn = ACT2FN[config.hi...

[View in documentation](modeling_poolformer.py_docs.md)

### `hidden_size`

Occurrences: 12

Context: ...Patch Embeddings.     """      def __init__(self, hidden_size, num_channels, patch_size, stride, padding, norm_...

[View in documentation](modeling_poolformer.py_docs.md)

### `hidden_sizes`

Occurrences: 7

Context: ...hannels=config.num_channels if i == 0 else config.hidden_sizes[i - 1],                     hidden_size=config.hi...

[View in documentation](modeling_poolformer.py_docs.md)

### `hidden_states`

Occurrences: 44

Context: ...self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         return dr...

[View in documentation](modeling_poolformer.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_poolformer.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...lformer"     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_modules = ["PoolFormerLay...

[View in documentation](modeling_poolformer.py_docs.md)

### `intermediate_size`

Occurrences: 6

Context: ...__init__(self, config, dropout_prob, hidden_size, intermediate_size):         super().__init__()         self.conv1 =...

[View in documentation](modeling_poolformer.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_poolformer.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...projection = nn.Conv2d(num_channels, hidden_size, kernel_size=patch_size, stride=stride, padding=padding)      ...

[View in documentation](modeling_poolformer.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...e)          return BaseModelOutputWithNoAttention(last_hidden_state=hidden_states, hidden_states=all_hidden_states)  ...

[View in documentation](modeling_poolformer.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...(scaled_op)             outputs = ()              layer_output = self.output(self.after_norm(hidden_states))    ...

[View in documentation](modeling_poolformer.py_docs.md)

### `layer_outputs`

Occurrences: 2

Context: ..._, blk in enumerate(block_layer):                 layer_outputs = blk(hidden_states)                 hidden_state...

[View in documentation](modeling_poolformer.py_docs.md)

### `layer_scale_init_value`

Occurrences: 4

Context: ...er_scale_1 = nn.Parameter(                 config.layer_scale_init_value * torch.ones(num_channels), requires_grad=True   ...

[View in documentation](modeling_poolformer.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_poolformer.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...erConfig     base_model_prefix = "poolformer"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_poolformer.py_docs.md)

### `mlp_ratio`

Occurrences: 1

Context: ...rmediate_size=int(config.hidden_sizes[i] * config.mlp_ratio),                         drop_path=dpr[cur + j],...

[View in documentation](modeling_poolformer.py_docs.md)

### `modeling_beit`

Occurrences: 2

Context: ..._name__)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop...

[View in documentation](modeling_poolformer.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_outputs import BaseModelOutputWithNoAttention, ImageClass...

[View in documentation](modeling_poolformer.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ion, ImageClassifierOutputWithNoAttention from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_poolformer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...o_split_modules = ["PoolFormerLayer"]      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_poolformer.py_docs.md)

### `norm_layer`

Occurrences: 3

Context: ..._size, num_channels, patch_size, stride, padding, norm_layer=None):         super().__init__()         patch_s...

[View in documentation](modeling_poolformer.py_docs.md)

### `num_channels`

Occurrences: 12

Context: ...ngs.     """      def __init__(self, hidden_size, num_channels, patch_size, stride, padding, norm_layer=None):  ...

[View in documentation](modeling_poolformer.py_docs.md)

### `num_encoder_blocks`

Occurrences: 2

Context: ...    embeddings = []         for i in range(config.num_encoder_blocks):             embeddings.append(                 ...

[View in documentation](modeling_poolformer.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.poolformer = Poo...

[View in documentation](modeling_poolformer.py_docs.md)

### `output_hidden_states`

Occurrences: 13

Context: ...List(blocks)      def forward(self, pixel_values, output_hidden_states=False, return_dict=True):         all_hidden_stat...

[View in documentation](modeling_poolformer.py_docs.md)

### `patch_embeddings`

Occurrences: 3

Context: ...[i],                 )             )         self.patch_embeddings = nn.ModuleList(embeddings)          # Transforme...

[View in documentation](modeling_poolformer.py_docs.md)

### `patch_size`

Occurrences: 8

Context: ...    def __init__(self, hidden_size, num_channels, patch_size, stride, padding, norm_layer=None):         super...

[View in documentation](modeling_poolformer.py_docs.md)

### `patch_sizes`

Occurrences: 1

Context: ...Embeddings(                     patch_size=config.patch_sizes[i],                     stride=config.strides[i],...

[View in documentation](modeling_poolformer.py_docs.md)

### `pixel_values`

Occurrences: 11

Context: ...m_layer else nn.Identity()      def forward(self, pixel_values):         embeddings = self.projection(pixel_valu...

[View in documentation](modeling_poolformer.py_docs.md)

### `pool_size`

Occurrences: 7

Context: ...lFormerPooling(nn.Module):     def __init__(self, pool_size):         super().__init__()         self.pool = ...

[View in documentation](modeling_poolformer.py_docs.md)

### `pooling_output`

Occurrences: 4

Context: ...es):         if self.use_layer_scale:             pooling_output = self.pooling(self.before_norm(hidden_states))  ...

[View in documentation](modeling_poolformer.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_poolformer.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_poolformer.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ...ayer_scale_init_value * torch.ones(num_channels), requires_grad=True             )             self.layer_scale_2...

[View in documentation](modeling_poolformer.py_docs.md)

### `return_dict`

Occurrences: 16

Context: ...d(self, pixel_values, output_hidden_states=False, return_dict=True):         all_hidden_states = () if output_h...

[View in documentation](modeling_poolformer.py_docs.md)

### `scaled_op`

Occurrences: 4

Context: ...ling(self.before_norm(hidden_states))             scaled_op = self.layer_scale_1.unsqueeze(-1).unsqueeze(-1) ...

[View in documentation](modeling_poolformer.py_docs.md)

### `sequence_output`

Occurrences: 5

Context: ...       return_dict=return_dict,         )         sequence_output = encoder_outputs[0]          if not return_dict:...

[View in documentation](modeling_poolformer.py_docs.md)

### `torch`

Occurrences: 15

Context: ...ns.abc from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_poolformer.py_docs.md)

### `transformers.models.beit.modeling_beit.BeitDropPath`

Occurrences: 1

Context: ...* random_tensor     return output   # Copied from transformers.models.beit.modeling_beit.BeitDropPath with Beit->PoolFormer class PoolFormerDropPath(nn...

[View in documentation](modeling_poolformer.py_docs.md)

### `transformers.models.beit.modeling_beit.drop_path`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_poolformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...PoolFormer model."""  import collections.abc from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_poolformer.py_docs.md)

### `use_layer_scale`

Occurrences: 4

Context: ...f drop_path > 0.0 else nn.Identity()         self.use_layer_scale = config.use_layer_scale         if config.use_la...

[View in documentation](modeling_poolformer.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if pixel_values is None:             rai...

[View in documentation](modeling_poolformer.py_docs.md)

