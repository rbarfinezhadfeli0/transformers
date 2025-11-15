# Keywords: modeling_efficientnet.py

**File**: `src/transformers/models/efficientnet/modeling_efficientnet.py`
**Keywords extracted**: 121

---

## Keyword Index

### `ACT2FN`

Occurrences: 6

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_efficientnet.py_docs.md)

### `BaseModelOutputWithNoAttention`

Occurrences: 3

Context: ...port ACT2FN from ...modeling_outputs import (     BaseModelOutputWithNoAttention,     BaseModelOutputWithPoolingAndNoAttention,   ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `BaseModelOutputWithPoolingAndNoAttention`

Occurrences: 3

Context: ... import (     BaseModelOutputWithNoAttention,     BaseModelOutputWithPoolingAndNoAttention,     ImageClassifierOutputWithNoAttention, ) from...

[View in documentation](modeling_efficientnet.py_docs.md)

### `EfficientNet`

Occurrences: 3

Context: ...s and # limitations under the License. """PyTorch EfficientNet model."""  import math from typing import Optiona...

[View in documentation](modeling_efficientnet.py_docs.md)

### `EfficientNetBlock`

Occurrences: 2

Context: ... embeddings          return hidden_states   class EfficientNetBlock(nn.Module):     r"""     This corresponds to the ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `EfficientNetConfig`

Occurrences: 13

Context: ..., logging from .configuration_efficientnet import EfficientNetConfig   logger = logging.get_logger(__name__)   def rou...

[View in documentation](modeling_efficientnet.py_docs.md)

### `EfficientNetDepthwiseConv2d`

Occurrences: 2

Context: ...vation(features)          return features   class EfficientNetDepthwiseConv2d(nn.Conv2d):     def __init__(         self,      ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `EfficientNetDepthwiseLayer`

Occurrences: 2

Context: ...den_states)          return hidden_states   class EfficientNetDepthwiseLayer(nn.Module):     r"""     This corresponds to the ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `EfficientNetEmbeddings`

Occurrences: 2

Context: ...t[1], correct[1], correct[0], correct[0])   class EfficientNetEmbeddings(nn.Module):     r"""     A module that correspond...

[View in documentation](modeling_efficientnet.py_docs.md)

### `EfficientNetEncoder`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class EfficientNetEncoder(nn.Module):     r"""     Forward propagates the e...

[View in documentation](modeling_efficientnet.py_docs.md)

### `EfficientNetExpansionLayer`

Occurrences: 2

Context: ...     padding_mode=padding_mode,         )   class EfficientNetExpansionLayer(nn.Module):     r"""     This corresponds to the ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `EfficientNetFinalBlockLayer`

Occurrences: 2

Context: ...den_states)          return hidden_states   class EfficientNetFinalBlockLayer(nn.Module):     r"""     This corresponds to the ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `EfficientNetForImageClassification`

Occurrences: 2

Context: ...features), e.g.     for ImageNet.     """ ) class EfficientNetForImageClassification(EfficientNetPreTrainedModel):     def __init__(se...

[View in documentation](modeling_efficientnet.py_docs.md)

### `EfficientNetModel`

Occurrences: 3

Context: ... init.zeros_(module.bias)   @auto_docstring class EfficientNetModel(EfficientNetPreTrainedModel):     def __init__(se...

[View in documentation](modeling_efficientnet.py_docs.md)

### `EfficientNetPreTrainedModel`

Occurrences: 4

Context: ..._hidden_states,         )   @auto_docstring class EfficientNetPreTrainedModel(PreTrainedModel):     config: EfficientNetConfig ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `EfficientNetSqueezeExciteLayer`

Occurrences: 2

Context: ...den_states)          return hidden_states   class EfficientNetSqueezeExciteLayer(nn.Module):     r"""     This corresponds to the ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `FloatTensor`

Occurrences: 9

Context: ..._act]      def forward(self, hidden_states: torch.FloatTensor) -> torch.Tensor:         # Expand phase         ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...-8 # Copyright 2023 Google Research, Inc. and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_efficientnet.py_docs.md)

### `ImageClassifierOutputWithNoAttention`

Occurrences: 3

Context: ...    BaseModelOutputWithPoolingAndNoAttention,     ImageClassifierOutputWithNoAttention, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...ayer on top of the pooled features), e.g.     for ImageNet.     """ ) class EfficientNetForImageClassificati...

[View in documentation](modeling_efficientnet.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...oatTensor] = None,         labels: Optional[torch.LongTensor] = None,         output_hidden_states: Optional[b...

[View in documentation](modeling_efficientnet.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...    curr_block_num += 1          self.blocks = nn.ModuleList(blocks)         self.top_conv = nn.Conv2d(       ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `Optional`

Occurrences: 10

Context: ...ientNet model."""  import math from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_efficientnet.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...tWithNoAttention, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_efficientnet.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch EfficientNet model."""  import math from typing i...

[View in documentation](modeling_efficientnet.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ..., ceil_mode=True)         else:             raise ValueError(f"config.pooling must be one of ['mean', 'max'] g...

[View in documentation](modeling_efficientnet.py_docs.md)

### `__init__`

Occurrences: 20

Context: ...tem module of the original work.     """      def __init__(self, config: EfficientNetConfig):         super(...

[View in documentation](modeling_efficientnet.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ..._split_modules = []      @torch.no_grad()     def _init_weights(self, module: nn.Module):         """Initialize t...

[View in documentation](modeling_efficientnet.py_docs.md)

### `act_expand`

Occurrences: 2

Context: ...t_reduce = ACT2FN[config.hidden_act]         self.act_expand = nn.Sigmoid()      def forward(self, hidden_stat...

[View in documentation](modeling_efficientnet.py_docs.md)

### `act_reduce`

Occurrences: 2

Context: ...           padding="same",         )         self.act_reduce = ACT2FN[config.hidden_act]         self.act_expa...

[View in documentation](modeling_efficientnet.py_docs.md)

### `adjust_padding`

Occurrences: 9

Context: ...   stride: int,         kernel_size: int,         adjust_padding: bool,     ):         super().__init__()         ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `all_hidden_states`

Occurrences: 4

Context: ...     ) -> BaseModelOutputWithNoAttention:         all_hidden_states = (hidden_states,) if output_hidden_states else N...

[View in documentation](modeling_efficientnet.py_docs.md)

### `apply_dropout`

Occurrences: 2

Context: ...ol     ):         super().__init__()         self.apply_dropout = stride == 1 and not id_skip         self.projec...

[View in documentation](modeling_efficientnet.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_efficientnet import ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...TrainedModel):     config: EfficientNetConfig     base_model_prefix = "efficientnet"     main_input_name = "pixel_val...

[View in documentation](modeling_efficientnet.py_docs.md)

### `batch_norm_eps`

Occurrences: 5

Context: ...tchnorm = nn.BatchNorm2d(self.out_dim, eps=config.batch_norm_eps, momentum=config.batch_norm_momentum)         sel...

[View in documentation](modeling_efficientnet.py_docs.md)

### `batch_norm_momentum`

Occurrences: 4

Context: ...t_dim, eps=config.batch_norm_eps, momentum=config.batch_norm_momentum)         self.activation = ACT2FN[config.hidden_a...

[View in documentation](modeling_efficientnet.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...self.pooler(last_hidden_state)         # Reshape (batch_size, 1280, 1 , 1) -> (batch_size, 1280)         poole...

[View in documentation](modeling_efficientnet.py_docs.md)

### `ceil_mode`

Occurrences: 2

Context: ...    self.pooler = nn.AvgPool2d(config.hidden_dim, ceil_mode=True)         elif config.pooling_type == "max": ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `configuration_efficientnet`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_efficientnet import EfficientNetConfig   logger = logging.get_...

[View in documentation](modeling_efficientnet.py_docs.md)

### `conv_pad`

Occurrences: 2

Context: ...).__init__()         self.stride = stride         conv_pad = "valid" if self.stride == 2 else "same"        ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `correct_pad`

Occurrences: 2

Context: ...new_dim += divisor      return int(new_dim)   def correct_pad(kernel_size: Union[int, tuple], adjust: bool = Tr...

[View in documentation](modeling_efficientnet.py_docs.md)

### `curr_block_num`

Occurrences: 4

Context: ...ts(n) for n in config.num_block_repeats)          curr_block_num = 0         blocks = []         for i in range(nu...

[View in documentation](modeling_efficientnet.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...s.hidden_states,         )   @auto_docstring(     custom_intro="""     EfficientNet Model with an image classifi...

[View in documentation](modeling_efficientnet.py_docs.md)

### `depth_coefficient`

Occurrences: 3

Context: ...nit__()         self.config = config         self.depth_coefficient = config.depth_coefficient          def round_rep...

[View in documentation](modeling_efficientnet.py_docs.md)

### `depth_divisor`

Occurrences: 1

Context: ...on depth multiplier.     """     divisor = config.depth_divisor     num_channels *= config.width_coefficient     ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `depth_multiplier`

Occurrences: 2

Context: ...nit__(         self,         in_channels,         depth_multiplier=1,         kernel_size=3,         stride=1,      ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `depthwise_act`

Occurrences: 2

Context: ...config.batch_norm_momentum         )         self.depthwise_act = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_efficientnet.py_docs.md)

### `depthwise_conv`

Occurrences: 4

Context: ..._pad = nn.ZeroPad2d(padding=padding)         self.depthwise_conv = EfficientNetDepthwiseConv2d(             in_dim...

[View in documentation](modeling_efficientnet.py_docs.md)

### `depthwise_conv_pad`

Occurrences: 2

Context: ...kernel_size, adjust=adjust_padding)          self.depthwise_conv_pad = nn.ZeroPad2d(padding=padding)         self.dept...

[View in documentation](modeling_efficientnet.py_docs.md)

### `depthwise_norm`

Occurrences: 2

Context: ...dding=conv_pad, bias=False         )         self.depthwise_norm = nn.BatchNorm2d(             num_features=in_dim...

[View in documentation](modeling_efficientnet.py_docs.md)

### `depthwise_padding`

Occurrences: 1

Context: ...    adjust_padding = curr_block_num not in config.depthwise_padding                 drop_rate = config.drop_connect_r...

[View in documentation](modeling_efficientnet.py_docs.md)

### `dim_se`

Occurrences: 3

Context: ...m = expand_dim if expand else in_dim         self.dim_se = max(1, int(in_dim * config.squeeze_expansion_ra...

[View in documentation](modeling_efficientnet.py_docs.md)

### `drop_connect_rate`

Occurrences: 1

Context: ...thwise_padding                 drop_rate = config.drop_connect_rate * curr_block_num / num_blocks                  bl...

[View in documentation](modeling_efficientnet.py_docs.md)

### `drop_rate`

Occurrences: 9

Context: ...etConfig, in_dim: int, out_dim: int, stride: int, drop_rate: float, id_skip: bool     ):         super().__in...

[View in documentation](modeling_efficientnet.py_docs.md)

### `dropout_rate`

Occurrences: 1

Context: ...r head         self.dropout = nn.Dropout(p=config.dropout_rate)         self.classifier = nn.Linear(config.hidde...

[View in documentation](modeling_efficientnet.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...rror("You have to specify pixel_values")          embedding_output = self.embeddings(pixel_values)          encoder_...

[View in documentation](modeling_efficientnet.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...g_output = self.embeddings(pixel_values)          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `expand_act`

Occurrences: 2

Context: ...=out_dim, eps=config.batch_norm_eps)         self.expand_act = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_efficientnet.py_docs.md)

### `expand_bn`

Occurrences: 2

Context: ...",             bias=False,         )         self.expand_bn = nn.BatchNorm2d(num_features=out_dim, eps=config...

[View in documentation](modeling_efficientnet.py_docs.md)

### `expand_conv`

Occurrences: 2

Context: ...de: int):         super().__init__()         self.expand_conv = nn.Conv2d(             in_channels=in_dim,     ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `expand_dim`

Occurrences: 3

Context: ...__(self, config: EfficientNetConfig, in_dim: int, expand_dim: int, expand: bool = False):         super().__in...

[View in documentation](modeling_efficientnet.py_docs.md)

### `expand_in_dim`

Occurrences: 5

Context: ...     self.expand = self.expand_ratio != 1         expand_in_dim = in_dim * expand_ratio          if self.expand: ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `expand_ratio`

Occurrences: 10

Context: ...de size to be used in convolution layers.         expand_ratio (`int`):             Expand ratio to set the outp...

[View in documentation](modeling_efficientnet.py_docs.md)

### `expand_ratios`

Occurrences: 1

Context: ...kernel_sizes[i]             expand_ratio = config.expand_ratios[i]              for j in range(round_repeats(conf...

[View in documentation](modeling_efficientnet.py_docs.md)

### `forward`

Occurrences: 9

Context: ...f.activation = ACT2FN[config.hidden_act]      def forward(self, pixel_values: torch.Tensor) -> torch.Tensor...

[View in documentation](modeling_efficientnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...tnet import EfficientNetConfig   logger = logging.get_logger(__name__)   def round_filters(config: EfficientNe...

[View in documentation](modeling_efficientnet.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...momentum)         self.activation = ACT2FN[config.hidden_act]      def forward(self, pixel_values: torch.Tenso...

[View in documentation](modeling_efficientnet.py_docs.md)

### `hidden_dim`

Occurrences: 4

Context: ...= nn.BatchNorm2d(             num_features=config.hidden_dim, eps=config.batch_norm_eps, momentum=config.batch...

[View in documentation](modeling_efficientnet.py_docs.md)

### `hidden_states`

Occurrences: 72

Context: ... ACT2FN[config.hidden_act]      def forward(self, hidden_states: torch.FloatTensor) -> torch.Tensor:         # Ex...

[View in documentation](modeling_efficientnet.py_docs.md)

### `id_skip`

Occurrences: 9

Context: ...int, out_dim: int, stride: int, drop_rate: float, id_skip: bool     ):         super().__init__()         s...

[View in documentation](modeling_efficientnet.py_docs.md)

### `in_channels`

Occurrences: 12

Context: ....Conv2d):     def __init__(         self,         in_channels,         depth_multiplier=1,         kernel_size=...

[View in documentation](modeling_efficientnet.py_docs.md)

### `in_dim`

Occurrences: 26

Context: ...   def __init__(self, config: EfficientNetConfig, in_dim: int, out_dim: int, stride: int):         super()...

[View in documentation](modeling_efficientnet.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_efficientnet.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...ientnet"     main_input_name = "pixel_values"     input_modalities = "image"     _no_split_modules = []      @torch....

[View in documentation](modeling_efficientnet.py_docs.md)

### `kernel_size`

Occurrences: 28

Context: ...ivisor      return int(new_dim)   def correct_pad(kernel_size: Union[int, tuple], adjust: bool = True):     r""...

[View in documentation](modeling_efficientnet.py_docs.md)

### `kernel_sizes`

Occurrences: 1

Context: ...onfig.strides[i]             kernel_size = config.kernel_sizes[i]             expand_ratio = config.expand_ratio...

[View in documentation](modeling_efficientnet.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...eturn BaseModelOutputWithNoAttention(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_efficientnet.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_efficientnet.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...Config     base_model_prefix = "efficientnet"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `math`

Occurrences: 2

Context: ...icense. """PyTorch EfficientNet model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_outputs import (     BaseModelOutputWithNoAttention,     ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...  ImageClassifierOutputWithNoAttention, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_efficientnet.py_docs.md)

### `new_dim`

Occurrences: 4

Context: ...     num_channels *= config.width_coefficient     new_dim = max(divisor, int(num_channels + divisor / 2) //...

[View in documentation](modeling_efficientnet.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ... = "image"     _no_split_modules = []      @torch.no_grad()     def _init_weights(self, module: nn.Module):...

[View in documentation](modeling_efficientnet.py_docs.md)

### `num_base_blocks`

Occurrences: 2

Context: ....ceil(self.depth_coefficient * repeats))          num_base_blocks = len(config.in_channels)         num_blocks = su...

[View in documentation](modeling_efficientnet.py_docs.md)

### `num_block_repeats`

Occurrences: 2

Context: ...num_blocks = sum(round_repeats(n) for n in config.num_block_repeats)          curr_block_num = 0         blocks = [] ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `num_blocks`

Occurrences: 2

Context: ...num_base_blocks = len(config.in_channels)         num_blocks = sum(round_repeats(n) for n in config.num_block_...

[View in documentation](modeling_efficientnet.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...)   def round_filters(config: EfficientNetConfig, num_channels: int):     r"""     Round number of filters based...

[View in documentation](modeling_efficientnet.py_docs.md)

### `num_features`

Occurrences: 4

Context: ...        )         self.expand_bn = nn.BatchNorm2d(num_features=out_dim, eps=config.batch_norm_eps)         self....

[View in documentation](modeling_efficientnet.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.config = config ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `out_channels`

Occurrences: 9

Context: ...rue,         padding_mode="zeros",     ):         out_channels = in_channels * depth_multiplier         super()....

[View in documentation](modeling_efficientnet.py_docs.md)

### `out_dim`

Occurrences: 19

Context: ...Config):         super().__init__()          self.out_dim = round_filters(config, 32)         self.padding ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `output_hidden_states`

Occurrences: 13

Context: ...        hidden_states: torch.FloatTensor,         output_hidden_states: Optional[bool] = False,         return_dict: Opt...

[View in documentation](modeling_efficientnet.py_docs.md)

### `output_size`

Occurrences: 1

Context: ...io))          self.squeeze = nn.AdaptiveAvgPool2d(output_size=1)         self.reduce = nn.Conv2d(             i...

[View in documentation](modeling_efficientnet.py_docs.md)

### `padding_mode`

Occurrences: 3

Context: ...0,         dilation=1,         bias=True,         padding_mode="zeros",     ):         out_channels = in_channel...

[View in documentation](modeling_efficientnet.py_docs.md)

### `pixel_values`

Occurrences: 9

Context: ... ACT2FN[config.hidden_act]      def forward(self, pixel_values: torch.Tensor) -> torch.Tensor:         features ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `pooled_output`

Occurrences: 10

Context: ...   last_hidden_state = encoder_outputs[0]         pooled_output = self.pooler(last_hidden_state)         # Reshap...

[View in documentation](modeling_efficientnet.py_docs.md)

### `pooler_output`

Occurrences: 2

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_efficientnet.py_docs.md)

### `pooling_type`

Occurrences: 2

Context: ...          # Final pooling layer         if config.pooling_type == "mean":             self.pooler = nn.AvgPool2d...

[View in documentation](modeling_efficientnet.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_efficientnet.py_docs.md)

### `project_bn`

Occurrences: 2

Context: ...",             bias=False,         )         self.project_bn = nn.BatchNorm2d(             num_features=out_di...

[View in documentation](modeling_efficientnet.py_docs.md)

### `project_conv`

Occurrences: 2

Context: ...ropout = stride == 1 and not id_skip         self.project_conv = nn.Conv2d(             in_channels=in_dim,     ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `return_dict`

Occurrences: 17

Context: ...ut_hidden_states: Optional[bool] = False,         return_dict: Optional[bool] = True,     ) -> BaseModelOutputW...

[View in documentation](modeling_efficientnet.py_docs.md)

### `round_filters`

Occurrences: 5

Context: ...fig   logger = logging.get_logger(__name__)   def round_filters(config: EfficientNetConfig, num_channels: int):  ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `round_repeats`

Occurrences: 3

Context: ...efficient = config.depth_coefficient          def round_repeats(repeats):             # Round number of block rep...

[View in documentation](modeling_efficientnet.py_docs.md)

### `squeeze_excite`

Occurrences: 2

Context: ...st_padding=adjust_padding,         )         self.squeeze_excite = EfficientNetSqueezeExciteLayer(             con...

[View in documentation](modeling_efficientnet.py_docs.md)

### `squeeze_expansion_ratio`

Occurrences: 1

Context: ...         self.dim_se = max(1, int(in_dim * config.squeeze_expansion_ratio))          self.squeeze = nn.AdaptiveAvgPool2d(ou...

[View in documentation](modeling_efficientnet.py_docs.md)

### `top_activation`

Occurrences: 2

Context: ...config.batch_norm_momentum         )         self.top_activation = ACT2FN[config.hidden_act]      def forward(    ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `top_bn`

Occurrences: 2

Context: ...",             bias=False,         )         self.top_bn = nn.BatchNorm2d(             num_features=config...

[View in documentation](modeling_efficientnet.py_docs.md)

### `top_conv`

Occurrences: 2

Context: ... self.blocks = nn.ModuleList(blocks)         self.top_conv = nn.Conv2d(             in_channels=out_dim,    ...

[View in documentation](modeling_efficientnet.py_docs.md)

### `torch`

Occurrences: 22

Context: ...t math from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_efficientnet.py_docs.md)

### `typing`

Occurrences: 1

Context: ..."PyTorch EfficientNet model."""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_efficientnet.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if pixel_values is None:             rai...

[View in documentation](modeling_efficientnet.py_docs.md)

### `width_coefficient`

Occurrences: 1

Context: ...= config.depth_divisor     num_channels *= config.width_coefficient     new_dim = max(divisor, int(num_channels + div...

[View in documentation](modeling_efficientnet.py_docs.md)

