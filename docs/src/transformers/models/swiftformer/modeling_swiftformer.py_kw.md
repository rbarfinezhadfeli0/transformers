# Keywords: modeling_swiftformer.py

**File**: `src/transformers/models/swiftformer/modeling_swiftformer.py`
**Keywords extracted**: 118

---

## Keyword Index

### `ACT2CLS`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2CLS from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_swiftformer.py_docs.md)

### `BaseModelOutputWithNoAttention`

Occurrences: 5

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithNoAttention, ImageClassifierOutputWithNoAttention from ...mod...

[View in documentation](modeling_swiftformer.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_swiftformer.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ons import ACT2CLS from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_swiftformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 MBZUAI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_swiftformer.py_docs.md)

### `ImageClassifierOutputWithNoAttention`

Occurrences: 3

Context: ...ng_outputs import BaseModelOutputWithNoAttention, ImageClassifierOutputWithNoAttention from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_swiftformer.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...dule.bias, 0)         elif isinstance(module, (nn.LayerNorm, nn.BatchNorm2d)):             init.constant_(mod...

[View in documentation](modeling_swiftformer.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...NoAttention]:         r"""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):          ...

[View in documentation](modeling_swiftformer.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...coder(config, dim=dim))          self.blocks = nn.ModuleList(blocks)      def forward(self, input):         fo...

[View in documentation](modeling_swiftformer.py_docs.md)

### `Optional`

Occurrences: 10

Context: ...el."""  import collections.abc from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_swiftformer.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tputWithNoAttention from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_swiftformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch SwiftFormer model."""  import collections.abc fro...

[View in documentation](modeling_swiftformer.py_docs.md)

### `SwiftFormer`

Occurrences: 5

Context: ...s and # limitations under the License. """PyTorch SwiftFormer model."""  import collections.abc from typing imp...

[View in documentation](modeling_swiftformer.py_docs.md)

### `SwiftFormerConfig`

Occurrences: 14

Context: ...g, logging from .configuration_swiftformer import SwiftFormerConfig   logger = logging.get_logger(__name__)   class S...

[View in documentation](modeling_swiftformer.py_docs.md)

### `SwiftFormerConvEncoder`

Occurrences: 5

Context: ...        x = self.norm(x)         return x   class SwiftFormerConvEncoder(nn.Module):     """     `SwiftFormerConvEncoder` ...

[View in documentation](modeling_swiftformer.py_docs.md)

### `SwiftFormerDropPath`

Occurrences: 2

Context: ...p_prob) * random_tensor     return output   class SwiftFormerDropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_swiftformer.py_docs.md)

### `SwiftFormerEfficientAdditiveAttention`

Occurrences: 4

Context: ...        x = self.drop(x)         return x   class SwiftFormerEfficientAdditiveAttention(nn.Module):     """     Efficient Additive Attent...

[View in documentation](modeling_swiftformer.py_docs.md)

### `SwiftFormerEmbeddings`

Occurrences: 2

Context: ...str:         return f"p={self.drop_prob}"   class SwiftFormerEmbeddings(nn.Module):     """     Embeddings layer consisti...

[View in documentation](modeling_swiftformer.py_docs.md)

### `SwiftFormerEncoder`

Occurrences: 2

Context: ...input = block(input)         return input   class SwiftFormerEncoder(nn.Module):     def __init__(self, config: SwiftF...

[View in documentation](modeling_swiftformer.py_docs.md)

### `SwiftFormerEncoderBlock`

Occurrences: 5

Context: ...th(self.layer_scale * x)         return x   class SwiftFormerEncoderBlock(nn.Module):     """     SwiftFormer Encoder Block...

[View in documentation](modeling_swiftformer.py_docs.md)

### `SwiftFormerForImageClassification`

Occurrences: 2

Context: ....hidden_states,         )   @auto_docstring class SwiftFormerForImageClassification(SwiftFormerPreTrainedModel):     def __init__(sel...

[View in documentation](modeling_swiftformer.py_docs.md)

### `SwiftFormerLocalRepresentation`

Occurrences: 3

Context: ...out = self.final(out)          return out   class SwiftFormerLocalRepresentation(nn.Module):     """     Local Representation modu...

[View in documentation](modeling_swiftformer.py_docs.md)

### `SwiftFormerMlp`

Occurrences: 2

Context: ...th(self.layer_scale * x)         return x   class SwiftFormerMlp(nn.Module):     """     MLP layer with 1*1 convol...

[View in documentation](modeling_swiftformer.py_docs.md)

### `SwiftFormerModel`

Occurrences: 3

Context: ... init.normal_(module.w_g)   @auto_docstring class SwiftFormerModel(SwiftFormerPreTrainedModel):     def __init__(sel...

[View in documentation](modeling_swiftformer.py_docs.md)

### `SwiftFormerPatchEmbedding`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class SwiftFormerPatchEmbedding(nn.Module):     """     Patch Embedding Layer con...

[View in documentation](modeling_swiftformer.py_docs.md)

### `SwiftFormerPreTrainedModel`

Occurrences: 4

Context: ..._hidden_states,         )   @auto_docstring class SwiftFormerPreTrainedModel(PreTrainedModel):     config: SwiftFormerConfig  ...

[View in documentation](modeling_swiftformer.py_docs.md)

### `SwiftFormerStage`

Occurrences: 2

Context: ...rop_path(self.linear(x))         return x   class SwiftFormerStage(GradientCheckpointingLayer):     """     A Swiftf...

[View in documentation](modeling_swiftformer.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...       if pixel_values is None:             raise ValueError("You have to specify pixel_values")          embe...

[View in documentation](modeling_swiftformer.py_docs.md)

### `__init__`

Occurrences: 24

Context: ...ut_channels, height/4, width/4]`     """      def __init__(self, config: SwiftFormerConfig):         super()...

[View in documentation](modeling_swiftformer.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...ormerEncoderBlock"]      @torch.no_grad()     def _init_weights(self, module: nn.Module) -> None:         """Init...

[View in documentation](modeling_swiftformer.py_docs.md)

### `act_layer`

Occurrences: 2

Context: ...n.Conv2d(in_features, hidden_features, 1)         act_layer = ACT2CLS[config.hidden_act]         self.act = a...

[View in documentation](modeling_swiftformer.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...ot None else self.config.use_return_dict          all_hidden_states = (hidden_states,) if output_hidden_states else N...

[View in documentation](modeling_swiftformer.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_swiftformer import S...

[View in documentation](modeling_swiftformer.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...eTrainedModel):     config: SwiftFormerConfig     base_model_prefix = "swiftformer"     main_input_name = "pixel_valu...

[View in documentation](modeling_swiftformer.py_docs.md)

### `batch_norm_eps`

Occurrences: 7

Context: ...          nn.BatchNorm2d(out_chs // 2, eps=config.batch_norm_eps),             nn.ReLU(),             nn.Conv2d(ou...

[View in documentation](modeling_swiftformer.py_docs.md)

### `batch_size`

Occurrences: 20

Context: ...nvolutional layers.      Input: tensor of shape `[batch_size, in_channels, height, width]`      Output: tensor...

[View in documentation](modeling_swiftformer.py_docs.md)

### `block_dpr`

Occurrences: 2

Context: ...       for block_idx in range(depth):             block_dpr = config.drop_path_rate * (block_idx + sum(layer_...

[View in documentation](modeling_swiftformer.py_docs.md)

### `block_idx`

Occurrences: 3

Context: ...er_depths[index]          blocks = []         for block_idx in range(depth):             block_dpr = config.d...

[View in documentation](modeling_swiftformer.py_docs.md)

### `cls_out`

Occurrences: 2

Context: ...put = sequence_output.flatten(2).mean(-1)         cls_out = self.head(sequence_output)         distillation...

[View in documentation](modeling_swiftformer.py_docs.md)

### `collections.abc`

Occurrences: 4

Context: ...License. """PyTorch SwiftFormer model."""  import collections.abc from typing import Optional, Union  import torch ...

[View in documentation](modeling_swiftformer.py_docs.md)

### `configuration_swiftformer`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_swiftformer import SwiftFormerConfig   logger = logging.get_l...

[View in documentation](modeling_swiftformer.py_docs.md)

### `depth_wise_conv`

Occurrences: 4

Context: ...n_dim = int(config.mlp_ratio * dim)          self.depth_wise_conv = nn.Conv2d(dim, dim, kernel_size=3, padding=1, g...

[View in documentation](modeling_swiftformer.py_docs.md)

### `dist_head`

Occurrences: 2

Context: ...lf.num_labels > 0 else nn.Identity()         self.dist_head = nn.Linear(embed_dims[-1], self.num_labels) if s...

[View in documentation](modeling_swiftformer.py_docs.md)

### `distillation_out`

Occurrences: 2

Context: ...     cls_out = self.head(sequence_output)         distillation_out = self.dist_head(sequence_output)         logits ...

[View in documentation](modeling_swiftformer.py_docs.md)

### `down_pad`

Occurrences: 1

Context: ...ide = config.down_stride         padding = config.down_pad         embed_dims = config.embed_dims          i...

[View in documentation](modeling_swiftformer.py_docs.md)

### `down_patch_size`

Occurrences: 1

Context: ...  super().__init__()          patch_size = config.down_patch_size         stride = config.down_stride         paddi...

[View in documentation](modeling_swiftformer.py_docs.md)

### `down_stride`

Occurrences: 1

Context: ... = config.down_patch_size         stride = config.down_stride         padding = config.down_pad         embed_d...

[View in documentation](modeling_swiftformer.py_docs.md)

### `drop_conv_encoder_rate`

Occurrences: 1

Context: ...e=1)         self.drop_path = nn.Dropout(p=config.drop_conv_encoder_rate)         self.layer_scale = nn.Parameter(torch.on...

[View in documentation](modeling_swiftformer.py_docs.md)

### `drop_mlp_rate`

Occurrences: 1

Context: ...tures, 1)         self.drop = nn.Dropout(p=config.drop_mlp_rate)      def forward(self, x):         x = self.norm...

[View in documentation](modeling_swiftformer.py_docs.md)

### `drop_path`

Occurrences: 15

Context: ...opied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_swiftformer.py_docs.md)

### `drop_path_rate`

Occurrences: 2

Context: ...uper().__init__()         self.drop_prob = config.drop_path_rate      def forward(self, hidden_states: torch.Tenso...

[View in documentation](modeling_swiftformer.py_docs.md)

### `drop_prob`

Occurrences: 6

Context: ...beit.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_swiftformer.py_docs.md)

### `embed_dim`

Occurrences: 3

Context: ...ims          in_chans = embed_dims[index]         embed_dim = embed_dims[index + 1]          patch_size = pat...

[View in documentation](modeling_swiftformer.py_docs.md)

### `embed_dims`

Occurrences: 15

Context: ...hs = config.num_channels         out_chs = config.embed_dims[0]         self.patch_embedding = nn.Sequential( ...

[View in documentation](modeling_swiftformer.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...rror("You have to specify pixel_values")          embedding_output = self.patch_embed(pixel_values)         encoder_...

[View in documentation](modeling_swiftformer.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...g_output = self.patch_embed(pixel_values)         encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_swiftformer.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_swiftformer.py_docs.md)

### `forward`

Occurrences: 12

Context: ...m_eps),             nn.ReLU(),         )      def forward(self, x):         return self.patch_embedding(x) ...

[View in documentation](modeling_swiftformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ormer import SwiftFormerConfig   logger = logging.get_logger(__name__)   class SwiftFormerPatchEmbedding(nn.Mo...

[View in documentation](modeling_swiftformer.py_docs.md)

### `global_queries`

Occurrences: 4

Context: ...ht = scaled_query_weight.softmax(dim=-1)          global_queries = torch.sum(scaled_query_weight * query, dim=1)  ...

[View in documentation](modeling_swiftformer.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...lf.network = nn.ModuleList(network)          self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_swiftformer.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...n_features, 1)         act_layer = ACT2CLS[config.hidden_act]         self.act = act_layer()         self.fc2 ...

[View in documentation](modeling_swiftformer.py_docs.md)

### `hidden_dim`

Occurrences: 3

Context: ...ig, dim: int):         super().__init__()         hidden_dim = int(config.mlp_ratio * dim)          self.depth...

[View in documentation](modeling_swiftformer.py_docs.md)

### `hidden_features`

Occurrences: 3

Context: ...eatures: int):         super().__init__()         hidden_features = int(in_features * config.mlp_ratio)         sel...

[View in documentation](modeling_swiftformer.py_docs.md)

### `hidden_states`

Occurrences: 14

Context: ...ob = config.drop_path_rate      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         return dr...

[View in documentation](modeling_swiftformer.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...layers.      Input: tensor of shape `[batch_size, in_channels, height, width]`      Output: tensor of shape `[b...

[View in documentation](modeling_swiftformer.py_docs.md)

### `in_chans`

Occurrences: 2

Context: ...d         embed_dims = config.embed_dims          in_chans = embed_dims[index]         embed_dim = embed_dim...

[View in documentation](modeling_swiftformer.py_docs.md)

### `in_chs`

Occurrences: 2

Context: ...ormerConfig):         super().__init__()          in_chs = config.num_channels         out_chs = config.em...

[View in documentation](modeling_swiftformer.py_docs.md)

### `in_features`

Occurrences: 6

Context: ...    def __init__(self, config: SwiftFormerConfig, in_features: int):         super().__init__()         hidden_...

[View in documentation](modeling_swiftformer.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2CLS from ....

[View in documentation](modeling_swiftformer.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...tformer"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_swiftformer.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_swiftformer.py_docs.md)

### `kernel_size`

Occurrences: 9

Context: ...tial(             nn.Conv2d(in_chs, out_chs // 2, kernel_size=3, stride=2, padding=1),             nn.BatchNorm...

[View in documentation](modeling_swiftformer.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...eturn BaseModelOutputWithNoAttention(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_swiftformer.py_docs.md)

### `layer_depths`

Occurrences: 7

Context: ...int) -> None:         super().__init__()          layer_depths = config.depths         dim = config.embed_dims[i...

[View in documentation](modeling_swiftformer.py_docs.md)

### `layer_scale`

Occurrences: 5

Context: ...out(p=config.drop_conv_encoder_rate)         self.layer_scale = nn.Parameter(torch.ones(dim).unsqueeze(-1).unsq...

[View in documentation](modeling_swiftformer.py_docs.md)

### `layer_scale_init_value`

Occurrences: 6

Context: ...0.0) -> None:         super().__init__()          layer_scale_init_value = config.layer_scale_init_value         use_layer...

[View in documentation](modeling_swiftformer.py_docs.md)

### `local_representation`

Occurrences: 2

Context: ...ayer_scale = config.use_layer_scale          self.local_representation = SwiftFormerLocalRepresentation(config, dim=dim)...

[View in documentation](modeling_swiftformer.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_swiftformer.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...rConfig     base_model_prefix = "swiftformer"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_swiftformer.py_docs.md)

### `mlp_ratio`

Occurrences: 2

Context: ...uper().__init__()         hidden_dim = int(config.mlp_ratio * dim)          self.depth_wise_conv = nn.Conv2d(...

[View in documentation](modeling_swiftformer.py_docs.md)

### `modeling_beit`

Occurrences: 1

Context: ...dding(x)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop...

[View in documentation](modeling_swiftformer.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...s init from ...activations import ACT2CLS from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_swiftformer.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithNoAttention, ImageClass...

[View in documentation](modeling_swiftformer.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ion, ImageClassifierOutputWithNoAttention from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_swiftformer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...modules = ["SwiftFormerEncoderBlock"]      @torch.no_grad()     def _init_weights(self, module: nn.Module) ...

[View in documentation](modeling_swiftformer.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...      super().__init__()          in_chs = config.num_channels         out_chs = config.embed_dims[0]         se...

[View in documentation](modeling_swiftformer.py_docs.md)

### `num_labels`

Occurrences: 9

Context: ...     embed_dims = config.embed_dims          self.num_labels = config.num_labels         self.swiftformer = Sw...

[View in documentation](modeling_swiftformer.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...idth]`      Output: tensor of shape `[batch_size, out_channels, height/4, width/4]`     """      def __init__(se...

[View in documentation](modeling_swiftformer.py_docs.md)

### `out_chs`

Occurrences: 6

Context: ..._()          in_chs = config.num_channels         out_chs = config.embed_dims[0]         self.patch_embeddi...

[View in documentation](modeling_swiftformer.py_docs.md)

### `output_hidden_states`

Occurrences: 17

Context: ...elf,         hidden_states: torch.Tensor,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_swiftformer.py_docs.md)

### `patch_embed`

Occurrences: 2

Context: ...onfig)         self.config = config          self.patch_embed = SwiftFormerPatchEmbedding(config)         self....

[View in documentation](modeling_swiftformer.py_docs.md)

### `patch_embedding`

Occurrences: 2

Context: ...      out_chs = config.embed_dims[0]         self.patch_embedding = nn.Sequential(             nn.Conv2d(in_chs, ou...

[View in documentation](modeling_swiftformer.py_docs.md)

### `patch_size`

Occurrences: 7

Context: ... index: int):         super().__init__()          patch_size = config.down_patch_size         stride = config....

[View in documentation](modeling_swiftformer.py_docs.md)

### `pixel_values`

Occurrences: 7

Context: ...del_prefix = "swiftformer"     main_input_name = "pixel_values"     input_modalities = "image"     supports_grad...

[View in documentation](modeling_swiftformer.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_swiftformer.py_docs.md)

### `query_weight`

Occurrences: 2

Context: ...rch.nn.functional.normalize(key, dim=-1)          query_weight = query @ self.w_g         scaled_query_weight = ...

[View in documentation](modeling_swiftformer.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_swiftformer.py_docs.md)

### `requires_grad`

Occurrences: 4

Context: ...eter(torch.ones(dim).unsqueeze(-1).unsqueeze(-1), requires_grad=True)      def forward(self, x):         input = ...

[View in documentation](modeling_swiftformer.py_docs.md)

### `return_dict`

Occurrences: 20

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Bas...

[View in documentation](modeling_swiftformer.py_docs.md)

### `scale_factor`

Occurrences: 2

Context: ... = nn.Parameter(torch.randn(dim, 1))         self.scale_factor = dim**-0.5         self.proj = nn.Linear(dim, di...

[View in documentation](modeling_swiftformer.py_docs.md)

### `scaled_query_weight`

Occurrences: 4

Context: ...          query_weight = query @ self.w_g         scaled_query_weight = query_weight * self.scale_factor         scaled...

[View in documentation](modeling_swiftformer.py_docs.md)

### `sequence_output`

Occurrences: 7

Context: ...      return_dict=return_dict,         )          sequence_output = outputs.last_hidden_state if return_dict else o...

[View in documentation](modeling_swiftformer.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True     _no_split_modules = ["SwiftFormerEncod...

[View in documentation](modeling_swiftformer.py_docs.md)

### `to_key`

Occurrences: 2

Context: ... self.to_query = nn.Linear(dim, dim)         self.to_key = nn.Linear(dim, dim)          self.w_g = nn.Para...

[View in documentation](modeling_swiftformer.py_docs.md)

### `to_query`

Occurrences: 2

Context: ... = 512):         super().__init__()          self.to_query = nn.Linear(dim, dim)         self.to_key = nn.Li...

[View in documentation](modeling_swiftformer.py_docs.md)

### `torch`

Occurrences: 21

Context: ...ns.abc from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_swiftformer.py_docs.md)

### `transformers.models.beit.modeling_beit.drop_path`

Occurrences: 1

Context: ...   return self.patch_embedding(x)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_swiftformer.py_docs.md)

### `trunc_normal_`

Occurrences: 1

Context: ...module, (nn.Conv2d, nn.Linear)):             init.trunc_normal_(module.weight, std=0.02)             if module.bi...

[View in documentation](modeling_swiftformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...wiftFormer model."""  import collections.abc from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_swiftformer.py_docs.md)

### `use_layer_scale`

Occurrences: 7

Context: ...nit_value = config.layer_scale_init_value         use_layer_scale = config.use_layer_scale          self.local_repr...

[View in documentation](modeling_swiftformer.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          all_hidden_states = (hidden_states,) if ...

[View in documentation](modeling_swiftformer.py_docs.md)

