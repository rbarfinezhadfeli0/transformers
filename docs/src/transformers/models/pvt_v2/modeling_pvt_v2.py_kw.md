# Keywords: modeling_pvt_v2.py

**File**: `src/transformers/models/pvt_v2/modeling_pvt_v2.py`
**Keywords extracted**: 147

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `AutoBackbone`

Occurrences: 2

Context: ... >>> from transformers import AutoImageProcessor, AutoBackbone         >>> import torch         >>> from PIL imp...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoImageProcessor, AutoBackbone         >>> import torch         >>...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `BackboneMixin`

Occurrences: 2

Context: ...ring, logging from ...utils.backbone_utils import BackboneMixin from .configuration_pvt_v2 import PvtV2Config   l...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `BackboneOutput`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BackboneOutput, BaseModelOutput, ImageClassifierOutput from ...m...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...r from ...modeling_outputs import BackboneOutput, BaseModelOutput, ImageClassifierOutput from ...modeling_utils imp...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `ConvNets`

Occurrences: 1

Context: ...m - 1)  # work with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape,...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `ConvNext`

Occurrences: 1

Context: ....convnext.modeling_convnext.ConvNextDropPath with ConvNext->Pvt class PvtV2DropPath(nn.Module):     """Drop ...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `ConvNextDropPath`

Occurrences: 1

Context: ...om transformers.models.convnext.modeling_convnext.ConvNextDropPath with ConvNext->Pvt class PvtV2DropPath(nn.Module)...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `FloatTensor`

Occurrences: 3

Context: ...orward(         self,         pixel_values: torch.FloatTensor,         output_attentions: Optional[bool] = Fals...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BackboneOutput, B...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... Ding Liang, Tong Lu, Ping Luo, Ling Shao and The HuggingFace Inc. team. # All rights reserved. # # Licensed un...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `Image`

Occurrences: 3

Context: ...ss PvtV2OverlapPatchEmbeddings(nn.Module):     """Image to Patch Embedding"""      def __init__(self, con...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `ImageClassifierOutput`

Occurrences: 3

Context: ...g_outputs import BackboneOutput, BaseModelOutput, ImageClassifierOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `ImageNet`

Occurrences: 1

Context: ...nal hidden state     of the [CLS] token) e.g. for ImageNet.     """ ) class PvtV2ForImageClassification(PvtV...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `LayerNorm`

Occurrences: 8

Context: ...[1] // 2),         )         self.layer_norm = nn.LayerNorm(hidden_size, eps=config.layer_norm_eps)      def ...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...ifierOutput]:         r"""         labels (`torch.LongTensor` of shape `(batch_size,)`, *optional*):          ...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `MaskFormer`

Occurrences: 1

Context: ...ackbone, to be used with frameworks like DETR and MaskFormer.     """ ) class PvtV2Backbone(PvtV2Model, Backbo...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...         )             )         self.blocks = nn.ModuleList(block_layers)          # Layer norm         self....

[View in documentation](modeling_pvt_v2.py_docs.md)

### `Optional`

Occurrences: 18

Context: ...h PVTv2 model."""  import math from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_pvt_v2.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ageClassifierOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `PvtV2Backbone`

Occurrences: 2

Context: ...meworks like DETR and MaskFormer.     """ ) class PvtV2Backbone(PvtV2Model, BackboneMixin):     def __init__(self...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `PvtV2BlockLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class PvtV2BlockLayer(nn.Module):     def __init__(self, config: PvtV2C...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `PvtV2Config`

Occurrences: 12

Context: ...t BackboneMixin from .configuration_pvt_v2 import PvtV2Config   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `PvtV2ConvFeedForwardNetwork`

Occurrences: 2

Context: ... (context_layer,)          return outputs   class PvtV2ConvFeedForwardNetwork(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `PvtV2DepthWiseConv`

Occurrences: 2

Context: ...         return embeddings, height, width   class PvtV2DepthWiseConv(nn.Module):     """     Depth-wise (DW) convoluti...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `PvtV2DropPath`

Occurrences: 2

Context: ...onvnext.ConvNextDropPath with ConvNext->Pvt class PvtV2DropPath(nn.Module):     """Drop paths (Stochastic Depth) ...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `PvtV2Encoder`

Occurrences: 2

Context: ...,)          return outputs, height, width   class PvtV2Encoder(nn.Module):     def __init__(self, config: PvtV2C...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `PvtV2EncoderLayer`

Occurrences: 2

Context: ...utput,) + outputs          return outputs   class PvtV2EncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `PvtV2ForImageClassification`

Occurrences: 2

Context: ...e [CLS] token) e.g. for ImageNet.     """ ) class PvtV2ForImageClassification(PvtV2PreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `PvtV2Model`

Occurrences: 4

Context: ... init.zeros_(module.bias)   @auto_docstring class PvtV2Model(PvtV2PreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `PvtV2OverlapPatchEmbeddings`

Occurrences: 2

Context: ...str:         return f"p={self.drop_prob}"   class PvtV2OverlapPatchEmbeddings(nn.Module):     """Image to Patch Embedding"""   ...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `PvtV2PreTrainedModel`

Occurrences: 4

Context: ...elf_attentions,         )   @auto_docstring class PvtV2PreTrainedModel(PreTrainedModel):     config: PvtV2Config     bas...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `PvtV2SelfAttention`

Occurrences: 2

Context: ...spose(1, 2)          return hidden_states   class PvtV2SelfAttention(nn.Module):     """Efficient self-attention mecha...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch PVTv2 model."""  import math from typing import O...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... self.num_attention_heads != 0:             raise ValueError(                 f"The hidden size ({self.hidden_...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `__init__`

Occurrences: 22

Context: ...ied in main path of residual blocks)."""      def __init__(self, drop_prob: Optional[float] = None) -> None:...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module: Union[nn.Linear, nn.Conv2d, nn.Laye...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `all_head_size`

Occurrences: 4

Context: ...den_size / self.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...,     ) -> Union[tuple, BaseModelOutput]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `all_self_attentions`

Occurrences: 8

Context: ...(self, hidden_states, output_attentions):         all_self_attentions = () if output_attentions else None         # fir...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...um_attention_heads})"             )          self.attention_head_size = int(self.hidden_size / self.num_attention_heads...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `attention_output`

Occurrences: 4

Context: ...t_attentions=output_attentions,         )         attention_output = self_attention_outputs[0]         outputs = sel...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ..._bias)         self.attn_drop = nn.Dropout(config.attention_probs_dropout_prob)         self.proj = nn.Linear(self.hidden_size, ...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `attention_scores`

Occurrences: 4

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `attn_drop`

Occurrences: 2

Context: ...all_head_size, bias=config.qkv_bias)         self.attn_drop = nn.Dropout(config.attention_probs_dropout_prob)...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `auto_docstring`

Occurrences: 8

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from ...utils.backbone_utils import Back...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...tils import auto_docstring, logging from ...utils.backbone_utils import BackboneMixin from .configuration_pvt_v2 i...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: PvtV2Config     base_model_prefix = "pvt_v2"     main_input_name = "pixel_values"  ...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `batch_size`

Occurrences: 17

Context: ...ward(self, hidden_states, height, width):         batch_size, seq_len, num_channels = hidden_states.shape     ...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `block_idx`

Occurrences: 2

Context: ...").tolist()         block_layers = []         for block_idx in range(config.depths[layer_idx]):             b...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `block_layers`

Occurrences: 3

Context: ...um(config.depths), device="cpu").tolist()         block_layers = []         for block_idx in range(config.depths...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `context_layer`

Occurrences: 7

Context: ...n_probs = self.attn_drop(attention_probs)         context_layer = (attention_probs @ value_layer).transpose(1, 2)...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     Pvt-v2 Model transformer with an image cl...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `drop_path`

Occurrences: 10

Context: ...opied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `drop_path_decays`

Occurrences: 2

Context: ...ock         # stochastic depth decay rule         drop_path_decays = torch.linspace(0, config.drop_path_rate, sum(co...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `drop_path_rate`

Occurrences: 1

Context: ...      drop_path_decays = torch.linspace(0, config.drop_path_rate, sum(config.depths), device="cpu").tolist()      ...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `drop_prob`

Occurrences: 8

Context: ...beit.drop_path def drop_path(input: torch.Tensor, drop_prob: float = 0.0, training: bool = False) -> torch.Te...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...ot None else self.config.use_return_dict          encoder_outputs = self.encoder(             pixel_values=pixel_va...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `extra_repr`

Occurrences: 1

Context: ...n_states, self.drop_prob, self.training)      def extra_repr(self) -> str:         return f"p={self.drop_prob}...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `fan_out`

Occurrences: 3

Context: ...  elif isinstance(module, nn.Conv2d):             fan_out = module.kernel_size[0] * module.kernel_size[1] *...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `feature_maps`

Occurrences: 8

Context: ...        >>> outputs = model(**inputs)         >>> feature_maps = outputs.feature_maps         >>> list(feature_m...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `forward`

Occurrences: 11

Context: ...t__()         self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tenso...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ....raw)          >>> processor = AutoImageProcessor.from_pretrained("OpenGVLab/pvt_v2_b0")         >>> model = AutoBa...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...tion_pvt_v2 import PvtV2Config   logger = logging.get_logger(__name__)   # Copied from transformers.models.bei...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...nit__()         self.config = config         self.gradient_checkpointing = False          # encoder layers         self.la...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...ig, hidden_features)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ..._size)         self.proj_drop = nn.Dropout(config.hidden_dropout_prob)          self.spatial_reduction_ratio = spatial_...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `hidden_features`

Occurrences: 5

Context: ...g: PvtV2Config,         in_features: int,         hidden_features: Optional[int] = None,         out_features: Opti...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `hidden_size`

Occurrences: 28

Context: ...0 else config.hidden_sizes[layer_idx - 1]         hidden_size = config.hidden_sizes[layer_idx]         self.pat...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `hidden_sizes`

Occurrences: 7

Context: ...config.num_channels if layer_idx == 0 else config.hidden_sizes[layer_idx - 1]         hidden_size = config.hidde...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `hidden_states`

Occurrences: 83

Context: ...self.drop_prob = drop_prob      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         return dr...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `in_features`

Occurrences: 4

Context: ...       self,         config: PvtV2Config,         in_features: int,         hidden_features: Optional[int] = No...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_pvt_v2.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ..._normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ..."pvt_v2"     main_input_name = "pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = T...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `keep_prob`

Occurrences: 3

Context: ... == 0.0 or not training:         return input     keep_prob = 1 - drop_prob     shape = (input.shape[0],) + (...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `kernel_size`

Occurrences: 5

Context: ...um_channels,             hidden_size,             kernel_size=patch_size,             stride=stride,           ...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ..._states = self.layer_norm(hidden_states)          key_layer = self.transpose_for_scores(self.key(hidden_state...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `layer_idx`

Occurrences: 19

Context: ...g"""      def __init__(self, config: PvtV2Config, layer_idx: int):         super().__init__()         patch_s...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `layer_norm`

Occurrences: 8

Context: ...// 2, patch_size[1] // 2),         )         self.layer_norm = nn.LayerNorm(hidden_size, eps=config.layer_norm...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `layer_norm_eps`

Occurrences: 6

Context: ...layer_norm = nn.LayerNorm(hidden_size, eps=config.layer_norm_eps)      def forward(self, pixel_values):         em...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...  mlp_output = self.drop_path(mlp_output)         layer_output = hidden_states + mlp_output          outputs = (...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...cks         for block in self.blocks:             layer_outputs = block(hidden_states, height, width, output_atte...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `linear_attention`

Occurrences: 5

Context: ...io: int):         super().__init__()         self.linear_attention = config.linear_attention          self.hidden_si...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(labels, logits, self.config)          if not retu...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ... PvtV2Config     base_model_prefix = "pvt_v2"     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `math`

Occurrences: 3

Context: ...r the License. """PyTorch PVTv2 model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `mlp_hidden_size`

Occurrences: 2

Context: ...m(hidden_size, eps=config.layer_norm_eps)         mlp_hidden_size = int(hidden_size * mlp_ratio)         self.mlp =...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `mlp_output`

Occurrences: 4

Context: ...tates = attention_output + hidden_states          mlp_output = self.mlp(self.layer_norm_2(hidden_states), heig...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `mlp_ratio`

Occurrences: 2

Context: ..._ratio: int = config.sr_ratios[layer_idx]         mlp_ratio: float = config.mlp_ratios[layer_idx]         sel...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `mlp_ratios`

Occurrences: 1

Context: ...tios[layer_idx]         mlp_ratio: float = config.mlp_ratios[layer_idx]         self.layer_norm_1 = nn.LayerNo...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `modeling_beit`

Occurrences: 1

Context: ..._name__)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `modeling_convnext`

Occurrences: 1

Context: ...tput   # Copied from transformers.models.convnext.modeling_convnext.ConvNextDropPath with ConvNext->Pvt class PvtV2Dr...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BackboneOutput, BaseModelOutput, ImageClas...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...t, BaseModelOutput, ImageClassifierOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `new_shape`

Occurrences: 2

Context: ...res(self, hidden_states) -> torch.Tensor:         new_shape = hidden_states.size()[:-1] + (self.num_attention...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module: Union[nn.Li...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...it__(self, config: PvtV2Config, hidden_size: int, num_attention_heads: int, spatial_reduction_ratio: int):         supe...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `num_channels`

Occurrences: 14

Context: ...       stride = config.strides[layer_idx]         num_channels = config.num_channels if layer_idx == 0 else conf...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `num_encoder_blocks`

Occurrences: 1

Context: ...vtV2EncoderLayer(config, i) for i in range(config.num_encoder_blocks)])      def forward(         self,         pixel_...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `num_features`

Occurrences: 1

Context: ...      super()._init_backbone(config)         self.num_features = config.hidden_sizes      @auto_docstring     de...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...e:         super().__init__(config)          self.num_labels = config.num_labels         self.pvt_v2 = PvtV2Mo...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...e.kernel_size[0] * module.kernel_size[1] * module.out_channels             fan_out //= module.groups            ...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `out_features`

Occurrences: 7

Context: ...   hidden_features: Optional[int] = None,         out_features: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `output_attentions`

Occurrences: 27

Context: ...         height: int,         width: int,         output_attentions: bool = False,     ) -> tuple[torch.Tensor]:     ...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `output_hidden_states`

Occurrences: 21

Context: ...utput_attentions: Optional[bool] = False,         output_hidden_states: Optional[bool] = False,         return_dict: Opt...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `patch_embedding`

Occurrences: 2

Context: ...dx: int):         super().__init__()         self.patch_embedding = PvtV2OverlapPatchEmbeddings(             config...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `patch_size`

Occurrences: 11

Context: ...yer_idx: int):         super().__init__()         patch_size = config.patch_sizes[layer_idx]         patch_siz...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `patch_sizes`

Occurrences: 1

Context: ...   super().__init__()         patch_size = config.patch_sizes[layer_idx]         patch_size = (patch_size, patc...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `pixel_values`

Occurrences: 15

Context: ...eps=config.layer_norm_eps)      def forward(self, pixel_values):         embeddings = self.proj(pixel_values)   ...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `proj_drop`

Occurrences: 2

Context: ...(self.hidden_size, self.hidden_size)         self.proj_drop = nn.Dropout(config.hidden_dropout_prob)         ...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `qkv_bias`

Occurrences: 3

Context: ...self.hidden_size, self.all_head_size, bias=config.qkv_bias)         self.key = nn.Linear(self.hidden_size, s...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...q_len, num_channels = hidden_states.shape         query_layer = self.transpose_for_scores(self.query(hidden_sta...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `random_tensor`

Occurrences: 3

Context: ...k with diff dim tensors, not just 2D ConvNets     random_tensor = keep_prob + torch.rand(shape, dtype=input.dtype...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests          >>> url = "http://images.cocodataset.org...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `return_dict`

Occurrences: 23

Context: ...ut_hidden_states: Optional[bool] = False,         return_dict: Optional[bool] = True,     ) -> Union[tuple, Bas...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...     ... )          >>> inputs = processor(image, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...h: int, output_attentions: bool = False):         self_attention_outputs = self.attention(             hidden_states=self....

[View in documentation](modeling_pvt_v2.py_docs.md)

### `seq_len`

Occurrences: 3

Context: ...idden_states, height, width):         batch_size, seq_len, num_channels = hidden_states.shape         hidde...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `sequence_output`

Occurrences: 12

Context: ...       return_dict=return_dict,         )         sequence_output = encoder_outputs[0]          if not return_dict:...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `spatial_reduction`

Occurrences: 4

Context: ...f.pool = nn.AdaptiveAvgPool2d(7)             self.spatial_reduction = nn.Conv2d(self.hidden_size, self.hidden_size, k...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `spatial_reduction_ratio`

Occurrences: 10

Context: ...nfig, hidden_size: int, num_attention_heads: int, spatial_reduction_ratio: int):         super().__init__()         self.li...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `sr_ratios`

Occurrences: 1

Context: ...dx]         spatial_reduction_ratio: int = config.sr_ratios[layer_idx]         mlp_ratio: float = config.mlp_...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `stage_names`

Occurrences: 1

Context: ...aps = ()         for idx, stage in enumerate(self.stage_names):             if stage in self.out_features:     ...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."pixel_values"     input_modalities = "image"     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `torch`

Occurrences: 23

Context: ...t math from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `transformers.models.beit.modeling_beit.drop_path`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.beit.modeling_beit.drop_path def drop_path(input: torch.Tensor, drop_prob: flo...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `transformers.models.convnext.modeling_convnext.ConvNextDropPath`

Occurrences: 1

Context: ...* random_tensor     return output   # Copied from transformers.models.convnext.modeling_convnext.ConvNextDropPath with ConvNext->Pvt class PvtV2DropPath(nn.Module)...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `transpose_for_scores`

Occurrences: 4

Context: ....hidden_size, eps=config.layer_norm_eps)      def transpose_for_scores(self, hidden_states) -> torch.Tensor:         new...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `trunc_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Linear):             init.trunc_normal_(module.weight, mean=0.0, std=self.config.initiali...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...nse. """PyTorch PVTv2 model."""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          encoder_outputs = self.encoder(         ...

[View in documentation](modeling_pvt_v2.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...spose_for_scores(self.key(hidden_states))         value_layer = self.transpose_for_scores(self.value(hidden_sta...

[View in documentation](modeling_pvt_v2.py_docs.md)

