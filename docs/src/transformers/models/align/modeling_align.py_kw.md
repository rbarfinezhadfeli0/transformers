# Keywords: modeling_align.py

**File**: `src/transformers/models/align/modeling_align.py`
**Keywords extracted**: 280

---

## Keyword Index

### `ACT2FN`

Occurrences: 6

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_align.py_docs.md)

### `ALIGN`

Occurrences: 4

Context: ...s and # limitations under the License. """PyTorch ALIGN model."""  import math from collections.abc impor...

[View in documentation](modeling_align.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ngAndNoAttention, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import app...

[View in documentation](modeling_align.py_docs.md)

### `AlignConfig`

Occurrences: 4

Context: ..._kwargs, logging from .configuration_align import AlignConfig, AlignTextConfig, AlignVisionConfig   logger = lo...

[View in documentation](modeling_align.py_docs.md)

### `AlignModel`

Occurrences: 9

Context: ...ros_(module.bias)         elif isinstance(module, AlignModel):             init.xavier_uniform_(module.text_pr...

[View in documentation](modeling_align.py_docs.md)

### `AlignOutput`

Occurrences: 3

Context: ...ensor]] = None   @dataclass @auto_docstring class AlignOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_align.py_docs.md)

### `AlignPreTrainedModel`

Occurrences: 5

Context: ...     return pooled_output   @auto_docstring class AlignPreTrainedModel(PreTrainedModel):     config: AlignConfig     bas...

[View in documentation](modeling_align.py_docs.md)

### `AlignText`

Occurrences: 4

Context: ...dels.bert.modeling_bert.BertSelfOutput with Bert->AlignText class AlignTextSelfOutput(nn.Module):     def __i...

[View in documentation](modeling_align.py_docs.md)

### `AlignTextAttention`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class AlignTextAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_align.py_docs.md)

### `AlignTextConfig`

Occurrences: 5

Context: ...ing from .configuration_align import AlignConfig, AlignTextConfig, AlignVisionConfig   logger = logging.get_logger(...

[View in documentation](modeling_align.py_docs.md)

### `AlignTextEmbeddings`

Occurrences: 3

Context: ...idden_states=all_hidden_states,         )   class AlignTextEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_align.py_docs.md)

### `AlignTextEncoder`

Occurrences: 2

Context: ...ntion_output)         return layer_output   class AlignTextEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_align.py_docs.md)

### `AlignTextIntermediate`

Occurrences: 2

Context: ..._bert.BertIntermediate with Bert->AlignText class AlignTextIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_align.py_docs.md)

### `AlignTextLayer`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class AlignTextLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_align.py_docs.md)

### `AlignTextModel`

Occurrences: 8

Context: ...ng the projection layer to the pooled output of [`AlignTextModel`].     image_embeds (`torch.FloatTensor` of shape...

[View in documentation](modeling_align.py_docs.md)

### `AlignTextModelOutput`

Occurrences: 1

Context: ...ooling of the last hidden states.     """ ) class AlignTextModelOutput(ModelOutput):     r"""     text_embeds (`torch.Fl...

[View in documentation](modeling_align.py_docs.md)

### `AlignTextOutput`

Occurrences: 2

Context: ...deling_bert.BertOutput with Bert->AlignText class AlignTextOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_align.py_docs.md)

### `AlignTextPooler`

Occurrences: 2

Context: ...ling_bert.BertPooler with Bert -> AlignText class AlignTextPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_align.py_docs.md)

### `AlignTextSelfAttention`

Occurrences: 2

Context: ...us()     return attn_output, attn_weights   class AlignTextSelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_align.py_docs.md)

### `AlignTextSelfOutput`

Occurrences: 2

Context: ...ng_bert.BertSelfOutput with Bert->AlignText class AlignTextSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_align.py_docs.md)

### `AlignVision`

Occurrences: 6

Context: ...ing_efficientnet.round_filters with EfficientNet->AlignVision def round_filters(config: AlignVisionConfig, num_...

[View in documentation](modeling_align.py_docs.md)

### `AlignVisionBlock`

Occurrences: 2

Context: ... embeddings          return hidden_states   class AlignVisionBlock(nn.Module):     r"""     This corresponds to the ...

[View in documentation](modeling_align.py_docs.md)

### `AlignVisionConfig`

Occurrences: 15

Context: ...ration_align import AlignConfig, AlignTextConfig, AlignVisionConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_align.py_docs.md)

### `AlignVisionDepthwiseConv2d`

Occurrences: 2

Context: ...thwiseConv2d with EfficientNet->AlignVision class AlignVisionDepthwiseConv2d(nn.Conv2d):     def __init__(         self,      ...

[View in documentation](modeling_align.py_docs.md)

### `AlignVisionDepthwiseLayer`

Occurrences: 2

Context: ...pthwiseLayer with EfficientNet->AlignVision class AlignVisionDepthwiseLayer(nn.Module):     r"""     This corresponds to the ...

[View in documentation](modeling_align.py_docs.md)

### `AlignVisionEmbeddings`

Occurrences: 2

Context: ...etEmbeddings with EfficientNet->AlignVision class AlignVisionEmbeddings(nn.Module):     r"""     A module that correspond...

[View in documentation](modeling_align.py_docs.md)

### `AlignVisionEncoder`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class AlignVisionEncoder(nn.Module):     r"""     Forward propagates the e...

[View in documentation](modeling_align.py_docs.md)

### `AlignVisionExpansionLayer`

Occurrences: 2

Context: ...pansionLayer with EfficientNet->AlignVision class AlignVisionExpansionLayer(nn.Module):     r"""     This corresponds to the ...

[View in documentation](modeling_align.py_docs.md)

### `AlignVisionFinalBlockLayer`

Occurrences: 2

Context: ...den_states)          return hidden_states   class AlignVisionFinalBlockLayer(nn.Module):     r"""     This corresponds to the ...

[View in documentation](modeling_align.py_docs.md)

### `AlignVisionModel`

Occurrences: 8

Context: ...batch_size, output_dim`):         The output of [`AlignVisionModel`].     text_model_output (`BaseModelOutputWithPoo...

[View in documentation](modeling_align.py_docs.md)

### `AlignVisionModelOutput`

Occurrences: 1

Context: ...ooling of the last hidden states.     """ ) class AlignVisionModelOutput(ModelOutput):     r"""     image_embeds (`torch.F...

[View in documentation](modeling_align.py_docs.md)

### `AlignVisionSqueezeExciteLayer`

Occurrences: 2

Context: ...eExciteLayer with EfficientNet->AlignVision class AlignVisionSqueezeExciteLayer(nn.Module):     r"""     This corresponds to the ...

[View in documentation](modeling_align.py_docs.md)

### `AutoProcessor`

Occurrences: 6

Context: ...ort requests         >>> from transformers import AutoProcessor, AlignVisionModel          >>> model = AlignVisio...

[View in documentation](modeling_align.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...   ```python         >>> from transformers import AutoTokenizer, AlignTextModel          >>> model = AlignTextMod...

[View in documentation](modeling_align.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithNoAttention,     BaseMode...

[View in documentation](modeling_align.py_docs.md)

### `BaseModelOutputWithNoAttention`

Occurrences: 2

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithNoAttention,     BaseModelOutputWithPooling,     BaseModelOut...

[View in documentation](modeling_align.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 5

Context: ...elOutput,     BaseModelOutputWithNoAttention,     BaseModelOutputWithPooling,     BaseModelOutputWithPoolingAndNoAttention, ) ...

[View in documentation](modeling_align.py_docs.md)

### `BaseModelOutputWithPoolingAndNoAttention`

Occurrences: 6

Context: ...hNoAttention,     BaseModelOutputWithPooling,     BaseModelOutputWithPoolingAndNoAttention, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_align.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->AlignText class AlignTextIntermediate(...

[View in documentation](modeling_align.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput with Bert->AlignText class AlignTextOutput(nn.Mod...

[View in documentation](modeling_align.py_docs.md)

### `BertPooler`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPooler with Bert -> AlignText class AlignTextPooler(nn.M...

[View in documentation](modeling_align.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->AlignText class AlignTextSelfOutput(nn...

[View in documentation](modeling_align.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_align.py_docs.md)

### `EfficientNet`

Occurrences: 8

Context: ...cientnet.modeling_efficientnet.round_filters with EfficientNet->AlignVision def round_filters(config: AlignVisio...

[View in documentation](modeling_align.py_docs.md)

### `EfficientNetDepthwiseLayer`

Occurrences: 1

Context: ...formers.models.efficientnet.modeling_efficientnet.EfficientNetDepthwiseLayer with EfficientNet->AlignVision class AlignVisionD...

[View in documentation](modeling_align.py_docs.md)

### `EfficientNetEmbeddings`

Occurrences: 1

Context: ...formers.models.efficientnet.modeling_efficientnet.EfficientNetEmbeddings with EfficientNet->AlignVision class AlignVisionE...

[View in documentation](modeling_align.py_docs.md)

### `EfficientNetExpansionLayer`

Occurrences: 1

Context: ...formers.models.efficientnet.modeling_efficientnet.EfficientNetExpansionLayer with EfficientNet->AlignVision class AlignVisionE...

[View in documentation](modeling_align.py_docs.md)

### `EfficientNetSqueezeExciteLayer`

Occurrences: 1

Context: ...formers.models.efficientnet.modeling_efficientnet.EfficientNetSqueezeExciteLayer with EfficientNet->AlignVision class AlignVisionS...

[View in documentation](modeling_align.py_docs.md)

### `FloatTensor`

Occurrences: 38

Context: ...t(ModelOutput):     r"""     image_embeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* r...

[View in documentation](modeling_align.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_align.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ght 2023 The Google Research Team Authors and The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](modeling_align.py_docs.md)

### `Image`

Occurrences: 2

Context: ...s:          ```python         >>> from PIL import Image         >>> import requests         >>> from tran...

[View in documentation](modeling_align.py_docs.md)

### `LayerNorm`

Occurrences: 10

Context: ...ype_vocab_size, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_align.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modeling_align.py_docs.md)

### `ModelOutput`

Occurrences: 4

Context: ...rt apply_chunking_to_forward from ...utils import ModelOutput, auto_docstring, can_return_tuple, filter_out_non...

[View in documentation](modeling_align.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...    curr_block_num += 1          self.blocks = nn.ModuleList(blocks)      def forward(         self,         h...

[View in documentation](modeling_align.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_align.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch ALIGN model."""  import math from collections.abc...

[View in documentation](modeling_align.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ....text_config, AlignTextConfig):             raise TypeError(                 "config.text_config is expected ...

[View in documentation](modeling_align.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_align.py_docs.md)

### `__init__`

Occurrences: 40

Context: ...tem module of the original work.     """      def __init__(self, config: AlignVisionConfig):         super()...

[View in documentation](modeling_align.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module: nn.Module):         """Initialize t...

[View in documentation](modeling_align.py_docs.md)

### `act_expand`

Occurrences: 2

Context: ...t_reduce = ACT2FN[config.hidden_act]         self.act_expand = nn.Sigmoid()      def forward(self, hidden_stat...

[View in documentation](modeling_align.py_docs.md)

### `act_reduce`

Occurrences: 2

Context: ...           padding="same",         )         self.act_reduce = ACT2FN[config.hidden_act]         self.act_expa...

[View in documentation](modeling_align.py_docs.md)

### `add_pooling_layer`

Occurrences: 3

Context: ...      def __init__(self, config: AlignTextConfig, add_pooling_layer: bool = True):         r"""         add_pooling_l...

[View in documentation](modeling_align.py_docs.md)

### `adjust_padding`

Occurrences: 9

Context: ...   stride: int,         kernel_size: int,         adjust_padding: bool,     ):         super().__init__()         ...

[View in documentation](modeling_align.py_docs.md)

### `align_loss`

Occurrences: 2

Context: ...device=logits.device), label_smoothing=0.1)   def align_loss(similarity: torch.Tensor) -> torch.Tensor:     ca...

[View in documentation](modeling_align.py_docs.md)

### `all_head_size`

Occurrences: 4

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_align.py_docs.md)

### `all_hidden_states`

Occurrences: 10

Context: ...BaseModelOutputWithPoolingAndNoAttention:         all_hidden_states = (hidden_states,) if output_hidden_states else N...

[View in documentation](modeling_align.py_docs.md)

### `all_self_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_align.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...ONS, PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_align.py_docs.md)

### `apply_dropout`

Occurrences: 2

Context: ...ol     ):         super().__init__()         self.apply_dropout = stride == 1 and not id_skip         self.projec...

[View in documentation](modeling_align.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...config.attention_probs_dropout_prob)         self.attention_dropout = config.attention_probs_dropout_prob         sel...

[View in documentation](modeling_align.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_align.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ates).view(hidden_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_align.py_docs.md)

### `attention_mask`

Occurrences: 26

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_align.py_docs.md)

### `attention_output`

Occurrences: 7

Context: ...tentions,             **kwargs,         )         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_align.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 2

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)         self.attention_dropout = config.attentio...

[View in documentation](modeling_align.py_docs.md)

### `attn_output`

Occurrences: 9

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_align.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_align.py_docs.md)

### `auto_docstring`

Occurrences: 13

Context: ...king_to_forward from ...utils import ModelOutput, auto_docstring, can_return_tuple, filter_out_non_signature_kwarg...

[View in documentation](modeling_align.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: AlignConfig     base_model_prefix = "align"     input_modalities = ["image", "text"...

[View in documentation](modeling_align.py_docs.md)

### `batch_norm_eps`

Occurrences: 4

Context: ...tchnorm = nn.BatchNorm2d(self.out_dim, eps=config.batch_norm_eps, momentum=config.batch_norm_momentum)         sel...

[View in documentation](modeling_align.py_docs.md)

### `batch_norm_momentum`

Occurrences: 3

Context: ...t_dim, eps=config.batch_norm_eps, momentum=config.batch_norm_momentum)         self.activation = ACT2FN[config.hidden_a...

[View in documentation](modeling_align.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...     image_embeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* returned when model is i...

[View in documentation](modeling_align.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 4

Context: ... hasattr(self, "token_type_ids"):                 buffered_token_type_ids = self.token_type_ids[:, :seq_length]            ...

[View in documentation](modeling_align.py_docs.md)

### `buffered_token_type_ids_expanded`

Occurrences: 4

Context: ...lf.token_type_ids[:, :seq_length]                 buffered_token_type_ids_expanded = buffered_token_type_ids.expand(input_shape[0], ...

[View in documentation](modeling_align.py_docs.md)

### `can_return_tuple`

Occurrences: 5

Context: ...from ...utils import ModelOutput, auto_docstring, can_return_tuple, filter_out_non_signature_kwargs, logging from .c...

[View in documentation](modeling_align.py_docs.md)

### `caption_loss`

Occurrences: 2

Context: ...ss(similarity: torch.Tensor) -> torch.Tensor:     caption_loss = contrastive_loss(similarity)     image_loss = c...

[View in documentation](modeling_align.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key.shape[-2]]       ...

[View in documentation](modeling_align.py_docs.md)

### `ceil_mode`

Occurrences: 2

Context: ...    self.pooler = nn.AvgPool2d(config.hidden_dim, ceil_mode=True)         elif config.pooling_type == "max": ...

[View in documentation](modeling_align.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ... config):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_align.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...nse. """PyTorch ALIGN model."""  import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_align.py_docs.md)

### `configuration_align`

Occurrences: 1

Context: ...e, filter_out_non_signature_kwargs, logging from .configuration_align import AlignConfig, AlignTextConfig, AlignVisionC...

[View in documentation](modeling_align.py_docs.md)

### `contrastive_loss`

Occurrences: 3

Context: ...ning/loss%20function/gpu/2021/03/07/CLIP.html def contrastive_loss(logits: torch.Tensor) -> torch.Tensor:     return...

[View in documentation](modeling_align.py_docs.md)

### `conv_pad`

Occurrences: 2

Context: ...).__init__()         self.stride = stride         conv_pad = "valid" if self.stride == 2 else "same"        ...

[View in documentation](modeling_align.py_docs.md)

### `correct_pad`

Occurrences: 3

Context: ...formers.models.efficientnet.modeling_efficientnet.correct_pad def correct_pad(kernel_size: Union[int, tuple], a...

[View in documentation](modeling_align.py_docs.md)

### `cross_entropy`

Occurrences: 1

Context: ...Tensor) -> torch.Tensor:     return nn.functional.cross_entropy(logits, torch.arange(len(logits), device=logits.d...

[View in documentation](modeling_align.py_docs.md)

### `curr_block_num`

Occurrences: 4

Context: ...ts(n) for n in config.num_block_repeats)          curr_block_num = 0         blocks = []         for i in range(nu...

[View in documentation](modeling_align.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Base class for vision model's outputs tha...

[View in documentation](modeling_align.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Any, Optional, Union  import t...

[View in documentation](modeling_align.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](modeling_align.py_docs.md)

### `depth_coefficient`

Occurrences: 3

Context: ...nConfig):         super().__init__()         self.depth_coefficient = config.depth_coefficient          def round_rep...

[View in documentation](modeling_align.py_docs.md)

### `depth_divisor`

Occurrences: 1

Context: ...on depth multiplier.     """     divisor = config.depth_divisor     num_channels *= config.width_coefficient     ...

[View in documentation](modeling_align.py_docs.md)

### `depth_multiplier`

Occurrences: 2

Context: ...nit__(         self,         in_channels,         depth_multiplier=1,         kernel_size=3,         stride=1,      ...

[View in documentation](modeling_align.py_docs.md)

### `depthwise_act`

Occurrences: 2

Context: ...config.batch_norm_momentum         )         self.depthwise_act = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_align.py_docs.md)

### `depthwise_conv`

Occurrences: 4

Context: ..._pad = nn.ZeroPad2d(padding=padding)         self.depthwise_conv = AlignVisionDepthwiseConv2d(             in_dim,...

[View in documentation](modeling_align.py_docs.md)

### `depthwise_conv_pad`

Occurrences: 2

Context: ...kernel_size, adjust=adjust_padding)          self.depthwise_conv_pad = nn.ZeroPad2d(padding=padding)         self.dept...

[View in documentation](modeling_align.py_docs.md)

### `depthwise_norm`

Occurrences: 2

Context: ...dding=conv_pad, bias=False         )         self.depthwise_norm = nn.BatchNorm2d(             num_features=in_dim...

[View in documentation](modeling_align.py_docs.md)

### `depthwise_padding`

Occurrences: 1

Context: ...    adjust_padding = curr_block_num not in config.depthwise_padding                 drop_rate = config.drop_connect_r...

[View in documentation](modeling_align.py_docs.md)

### `dim_se`

Occurrences: 3

Context: ...m = expand_dim if expand else in_dim         self.dim_se = max(1, int(in_dim * config.squeeze_expansion_ra...

[View in documentation](modeling_align.py_docs.md)

### `drop_connect_rate`

Occurrences: 1

Context: ...thwise_padding                 drop_rate = config.drop_connect_rate * curr_block_num / num_blocks                  bl...

[View in documentation](modeling_align.py_docs.md)

### `drop_rate`

Occurrences: 9

Context: ...onConfig, in_dim: int, out_dim: int, stride: int, drop_rate: float, id_skip: bool     ):         super().__in...

[View in documentation](modeling_align.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...opout(embeddings)         return embeddings   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_align.py_docs.md)

### `embedding_output`

Occurrences: 4

Context: ...ention_mask(attention_mask, input_shape)          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_align.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_align.py_docs.md)

### `encoder_outputs`

Occurrences: 7

Context: ...   inputs_embeds=inputs_embeds,         )         encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_align.py_docs.md)

### `expand_act`

Occurrences: 2

Context: ...=out_dim, eps=config.batch_norm_eps)         self.expand_act = ACT2FN[config.hidden_act]      def forward(self...

[View in documentation](modeling_align.py_docs.md)

### `expand_bn`

Occurrences: 2

Context: ...",             bias=False,         )         self.expand_bn = nn.BatchNorm2d(num_features=out_dim, eps=config...

[View in documentation](modeling_align.py_docs.md)

### `expand_conv`

Occurrences: 2

Context: ...de: int):         super().__init__()         self.expand_conv = nn.Conv2d(             in_channels=in_dim,     ...

[View in documentation](modeling_align.py_docs.md)

### `expand_dim`

Occurrences: 3

Context: ...t__(self, config: AlignVisionConfig, in_dim: int, expand_dim: int, expand: bool = False):         super().__in...

[View in documentation](modeling_align.py_docs.md)

### `expand_in_dim`

Occurrences: 5

Context: ...     self.expand = self.expand_ratio != 1         expand_in_dim = in_dim * expand_ratio          if self.expand: ...

[View in documentation](modeling_align.py_docs.md)

### `expand_ratio`

Occurrences: 10

Context: ...de size to be used in convolution layers.         expand_ratio (`int`):             Expand ratio to set the outp...

[View in documentation](modeling_align.py_docs.md)

### `expand_ratios`

Occurrences: 1

Context: ...kernel_sizes[i]             expand_ratio = config.expand_ratios[i]              for j in range(round_repeats(conf...

[View in documentation](modeling_align.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ...ed to make it broadcastable to all heads.         extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(...

[View in documentation](modeling_align.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_align.py_docs.md)

### `filter_out_non_signature_kwargs`

Occurrences: 3

Context: ...rt ModelOutput, auto_docstring, can_return_tuple, filter_out_non_signature_kwargs, logging from .configuration_align import AlignCo...

[View in documentation](modeling_align.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_align.py_docs.md)

### `forward`

Occurrences: 19

Context: ...f.activation = ACT2FN[config.hidden_act]      def forward(self, pixel_values: torch.Tensor) -> torch.Tensor...

[View in documentation](modeling_align.py_docs.md)

### `from`

Occurrences: 35

Context: ... License. """PyTorch ALIGN model."""  import math from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_align.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...lignTextModel          >>> model = AlignTextModel.from_pretrained("kakaobrain/align-base")         >>> tokenizer = ...

[View in documentation](modeling_align.py_docs.md)

### `from_seq_length`

Occurrences: 1

Context: ... a self-attention mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case...

[View in documentation](modeling_align.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...     extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(attention_mask, input_shape)          embedding_o...

[View in documentation](modeling_align.py_docs.md)

### `get_image_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_image_features(self, pixel_values: torch.FloatTensor) -> torch.F...

[View in documentation](modeling_align.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_align.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...nTextConfig, AlignVisionConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_align.py_docs.md)

### `get_text_features`

Occurrences: 2

Context: ...on_signature_kwargs()     @auto_docstring     def get_text_features(         self,         input_ids: Optional[torch....

[View in documentation](modeling_align.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      @can_return_tuple     def forward(  ...

[View in documentation](modeling_align.py_docs.md)

### `hidden_act`

Occurrences: 7

Context: ...momentum)         self.activation = ACT2FN[config.hidden_act]      def forward(self, pixel_values: torch.Tenso...

[View in documentation](modeling_align.py_docs.md)

### `hidden_dim`

Occurrences: 2

Context: ...n":             self.pooler = nn.AvgPool2d(config.hidden_dim, ceil_mode=True)         elif config.pooling_type...

[View in documentation](modeling_align.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is ...

[View in documentation](modeling_align.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.attention_head_size)   ...

[View in documentation](modeling_align.py_docs.md)

### `hidden_size`

Occurrences: 19

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.po...

[View in documentation](modeling_align.py_docs.md)

### `hidden_states`

Occurrences: 110

Context: ...den_state: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None   @dat...

[View in documentation](modeling_align.py_docs.md)

### `id_skip`

Occurrences: 9

Context: ...int, out_dim: int, stride: int, drop_rate: float, id_skip: bool     ):         super().__init__()         s...

[View in documentation](modeling_align.py_docs.md)

### `image_batch_size`

Occurrences: 2

Context: ... logits_per_image (`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot produ...

[View in documentation](modeling_align.py_docs.md)

### `image_embeds`

Occurrences: 13

Context: ...AlignVisionModelOutput(ModelOutput):     r"""     image_embeds (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_align.py_docs.md)

### `image_features`

Occurrences: 4

Context: ...Tensor:         r"""         Returns:             image_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_align.py_docs.md)

### `image_loss`

Occurrences: 2

Context: ...  caption_loss = contrastive_loss(similarity)     image_loss = contrastive_loss(similarity.t())     return (ca...

[View in documentation](modeling_align.py_docs.md)

### `image_utils`

Occurrences: 2

Context: ...ocessor, AlignModel         >>> from transformers.image_utils import load_image          >>> model = AlignModel...

[View in documentation](modeling_align.py_docs.md)

### `in_channels`

Occurrences: 11

Context: ....Conv2d):     def __init__(         self,         in_channels,         depth_multiplier=1,         kernel_size=...

[View in documentation](modeling_align.py_docs.md)

### `in_dim`

Occurrences: 26

Context: ...    def __init__(self, config: AlignVisionConfig, in_dim: int, out_dim: int, stride: int):         super()...

[View in documentation](modeling_align.py_docs.md)

### `inference_mode`

Occurrences: 3

Context: ...True, return_tensors="pt")         >>> with torch.inference_mode():         ...     text_features = model.get_text...

[View in documentation](modeling_align.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_align.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...itialize the weights"""         std = self.config.initializer_range         if isinstance(module, (nn.Linear, nn.Conv...

[View in documentation](modeling_align.py_docs.md)

### `input_ids`

Occurrences: 21

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         token...

[View in documentation](modeling_align.py_docs.md)

### `input_modalities`

Occurrences: 3

Context: ...: AlignConfig     base_model_prefix = "align"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_align.py_docs.md)

### `input_shape`

Occurrences: 13

Context: ...or:         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_align.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_align.py_docs.md)

### `inputs_embeds`

Occurrences: 20

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,     ) -> tor...

[View in documentation](modeling_align.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_align.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_align.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_align.py_docs.md)

### `kernel_size`

Occurrences: 27

Context: ...modeling_efficientnet.correct_pad def correct_pad(kernel_size: Union[int, tuple], adjust: bool = True):     r""...

[View in documentation](modeling_align.py_docs.md)

### `kernel_sizes`

Occurrences: 1

Context: ...onfig.strides[i]             kernel_size = config.kernel_sizes[i]             expand_ratio = config.expand_ratio...

[View in documentation](modeling_align.py_docs.md)

### `key_states`

Occurrences: 2

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_states = self.key(hidden_states).view(hidden_shape).tran...

[View in documentation](modeling_align.py_docs.md)

### `label_smoothing`

Occurrences: 1

Context: ... torch.arange(len(logits), device=logits.device), label_smoothing=0.1)   def align_loss(similarity: torch.Tensor) -...

[View in documentation](modeling_align.py_docs.md)

### `last_hidden_state`

Occurrences: 15

Context: ...ge_embeds: Optional[torch.FloatTensor] = None     last_hidden_state: Optional[torch.FloatTensor] = None     hidden_st...

[View in documentation](modeling_align.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...() if output_attentions else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_align.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_align.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...attentions if we output attention weights         layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_align.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states=hid...

[View in documentation](modeling_align.py_docs.md)

### `load_image`

Occurrences: 4

Context: ...         >>> from transformers.image_utils import load_image          >>> model = AlignModel.from_pretrained("...

[View in documentation](modeling_align.py_docs.md)

### `logits_per_image`

Occurrences: 8

Context: ...  Contrastive loss for image-text similarity.     logits_per_image (`torch.FloatTensor` of shape `(image_batch_size,...

[View in documentation](modeling_align.py_docs.md)

### `logits_per_text`

Occurrences: 7

Context: ...nts the image-text         similarity scores.     logits_per_text (`torch.FloatTensor` of shape `(text_batch_size, ...

[View in documentation](modeling_align.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...eTrainedModel):     config: AlignVisionConfig     main_input_name = "pixel_values"     input_modalities = "image"  ...

[View in documentation](modeling_align.py_docs.md)

### `math`

Occurrences: 2

Context: ...r the License. """PyTorch ALIGN model."""  import math from collections.abc import Callable from datacla...

[View in documentation](modeling_align.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)         self.token_type_embe...

[View in documentation](modeling_align.py_docs.md)

### `modeling_bert`

Occurrences: 4

Context: ... outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->AlignText class AlignTe...

[View in documentation](modeling_align.py_docs.md)

### `modeling_efficientnet`

Occurrences: 7

Context: ...   # Copied from transformers.models.efficientnet.modeling_efficientnet.round_filters with EfficientNet->AlignVision def ...

[View in documentation](modeling_align.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_align.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_align.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...seModelOutputWithPoolingAndNoAttention, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_align.py_docs.md)

### `new_dim`

Occurrences: 4

Context: ...     num_channels *= config.width_coefficient     new_dim = max(divisor, int(num_channels + divisor / 2) //...

[View in documentation](modeling_align.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module: nn.Module):...

[View in documentation](modeling_align.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_align.py_docs.md)

### `num_base_blocks`

Occurrences: 2

Context: ....ceil(self.depth_coefficient * repeats))          num_base_blocks = len(config.in_channels)         num_blocks = su...

[View in documentation](modeling_align.py_docs.md)

### `num_block_repeats`

Occurrences: 2

Context: ...num_blocks = sum(round_repeats(n) for n in config.num_block_repeats)          curr_block_num = 0         blocks = [] ...

[View in documentation](modeling_align.py_docs.md)

### `num_blocks`

Occurrences: 2

Context: ...num_base_blocks = len(config.in_channels)         num_blocks = sum(round_repeats(n) for n in config.num_block_...

[View in documentation](modeling_align.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...sion def round_filters(config: AlignVisionConfig, num_channels: int):     r"""     Round number of filters based...

[View in documentation](modeling_align.py_docs.md)

### `num_features`

Occurrences: 3

Context: ...        )         self.expand_bn = nn.BatchNorm2d(num_features=out_dim, eps=config.batch_norm_eps)         self....

[View in documentation](modeling_align.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...ist([AlignTextLayer(config) for i in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_align.py_docs.md)

### `out_channels`

Occurrences: 8

Context: ...rue,         padding_mode="zeros",     ):         out_channels = in_channels * depth_multiplier         super()....

[View in documentation](modeling_align.py_docs.md)

### `out_dim`

Occurrences: 18

Context: ...Config):         super().__init__()          self.out_dim = round_filters(config, 32)         self.padding ...

[View in documentation](modeling_align.py_docs.md)

### `output_attentions`

Occurrences: 27

Context: ...mask: Optional[torch.FloatTensor] = None,         output_attentions: Optional[bool] = False,         **kwargs,     ) ...

[View in documentation](modeling_align.py_docs.md)

### `output_dim`

Occurrences: 6

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, output_dim)` *optional* returned when model is initialized w...

[View in documentation](modeling_align.py_docs.md)

### `output_hidden_states`

Occurrences: 30

Context: ...        hidden_states: torch.FloatTensor,         output_hidden_states: Optional[bool] = False,         return_dict: Opt...

[View in documentation](modeling_align.py_docs.md)

### `output_size`

Occurrences: 1

Context: ...io))          self.squeeze = nn.AdaptiveAvgPool2d(output_size=1)         self.reduce = nn.Conv2d(             i...

[View in documentation](modeling_align.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_align.py_docs.md)

### `padding_idx`

Occurrences: 3

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_align.py_docs.md)

### `padding_mode`

Occurrences: 3

Context: ...0,         dilation=1,         bias=True,         padding_mode="zeros",     ):         out_channels = in_channel...

[View in documentation](modeling_align.py_docs.md)

### `pixel_values`

Occurrences: 13

Context: ... ACT2FN[config.hidden_act]      def forward(self, pixel_values: torch.Tensor) -> torch.Tensor:         features ...

[View in documentation](modeling_align.py_docs.md)

### `pooled_output`

Occurrences: 13

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_align.py_docs.md)

### `pooler_output`

Occurrences: 7

Context: ... obtained by applying the projection layer to the pooler_output.     """      image_embeds: Optional[torch.FloatT...

[View in documentation](modeling_align.py_docs.md)

### `pooling_type`

Occurrences: 2

Context: ...          # Final pooling layer         if config.pooling_type == "mean":             self.pooler = nn.AvgPool2d...

[View in documentation](modeling_align.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_align.py_docs.md)

### `position_ids`

Occurrences: 18

Context: ... nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_align.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_align.py_docs.md)

### `project_bn`

Occurrences: 2

Context: ...",             bias=False,         )         self.project_bn = nn.BatchNorm2d(             num_features=out_di...

[View in documentation](modeling_align.py_docs.md)

### `project_conv`

Occurrences: 2

Context: ...ropout = stride == 1 and not id_skip         self.project_conv = nn.Conv2d(             in_channels=in_dim,     ...

[View in documentation](modeling_align.py_docs.md)

### `projection_dim`

Occurrences: 5

Context: ...last_hidden_state)         # Reshape (batch_size, projection_dim, 1 , 1) -> (batch_size, projection_dim)         p...

[View in documentation](modeling_align.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_align.py_docs.md)

### `query_states`

Occurrences: 2

Context: ...put_shape, -1, self.attention_head_size)          query_states = self.query(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_align.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_align.py_docs.md)

### `requests`

Occurrences: 2

Context: ...     >>> from PIL import Image         >>> import requests         >>> from transformers import AutoProcesso...

[View in documentation](modeling_align.py_docs.md)

### `return_dict`

Occurrences: 19

Context: ...ut_hidden_states: Optional[bool] = False,         return_dict: Optional[bool] = True,     ) -> BaseModelOutputW...

[View in documentation](modeling_align.py_docs.md)

### `return_loss`

Occurrences: 4

Context: ...nsor` of shape `(1,)`, *optional*, returned when `return_loss` is `True`):         Contrastive loss for image-t...

[View in documentation](modeling_align.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...oto of a cat", "a photo of a dog"], padding=True, return_tensors="pt")          >>> outputs = model(**inputs)     ...

[View in documentation](modeling_align.py_docs.md)

### `round_filters`

Occurrences: 5

Context: ...formers.models.efficientnet.modeling_efficientnet.round_filters with EfficientNet->AlignVision def round_filters(...

[View in documentation](modeling_align.py_docs.md)

### `round_repeats`

Occurrences: 3

Context: ...efficient = config.depth_coefficient          def round_repeats(repeats):             # Round number of block rep...

[View in documentation](modeling_align.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...  **kwargs,     ) -> tuple[torch.Tensor]:         self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_align.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...  **kwargs,     ) -> tuple[torch.Tensor]:         self_outputs = self.self(             hidden_states,          ...

[View in documentation](modeling_align.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = AlignTextAttention(c...

[View in documentation](modeling_align.py_docs.md)

### `seq_length`

Occurrences: 8

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_align.py_docs.md)

### `sequence_output`

Occurrences: 3

Context: ...ict=True,             **kwargs,         )         sequence_output = encoder_outputs[0]         pooled_output = self...

[View in documentation](modeling_align.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_align.py_docs.md)

### `squeeze_excite`

Occurrences: 2

Context: ...st_padding=adjust_padding,         )         self.squeeze_excite = AlignVisionSqueezeExciteLayer(             conf...

[View in documentation](modeling_align.py_docs.md)

### `squeeze_expansion_ratio`

Occurrences: 1

Context: ...         self.dim_se = max(1, int(in_dim * config.squeeze_expansion_ratio))          self.squeeze = nn.AdaptiveAvgPool2d(ou...

[View in documentation](modeling_align.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 2

Context: ...ign"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_align.py_docs.md)

### `temperature_init_value`

Occurrences: 2

Context: ...   init.constant_(module.temperature, self.config.temperature_init_value)         elif isinstance(module, nn.Embedding):  ...

[View in documentation](modeling_align.py_docs.md)

### `text_batch_size`

Occurrences: 2

Context: ...(`torch.FloatTensor` of shape `(image_batch_size, text_batch_size)`):         The scaled dot product scores between...

[View in documentation](modeling_align.py_docs.md)

### `text_config`

Occurrences: 7

Context: ..._init__(config)          if not isinstance(config.text_config, AlignTextConfig):             raise TypeError(  ...

[View in documentation](modeling_align.py_docs.md)

### `text_embed_dim`

Occurrences: 2

Context: ...ojection_dim = config.projection_dim         self.text_embed_dim = text_config.hidden_size          self.text_mode...

[View in documentation](modeling_align.py_docs.md)

### `text_embeds`

Occurrences: 15

Context: ...s AlignTextModelOutput(ModelOutput):     r"""     text_embeds (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_align.py_docs.md)

### `text_features`

Occurrences: 4

Context: ...Tensor:         r"""         Returns:             text_features (`torch.FloatTensor` of shape `(batch_size, outpu...

[View in documentation](modeling_align.py_docs.md)

### `text_model`

Occurrences: 3

Context: ...embed_dim = text_config.hidden_size          self.text_model = AlignTextModel(text_config)         self.vision...

[View in documentation](modeling_align.py_docs.md)

### `text_model_output`

Occurrences: 4

Context: ...:         The output of [`AlignVisionModel`].     text_model_output (`BaseModelOutputWithPooling`):         The outpu...

[View in documentation](modeling_align.py_docs.md)

### `text_outputs`

Occurrences: 5

Context: ...et_text_features(**inputs)         ```"""         text_outputs = self.text_model(             input_ids=input_id...

[View in documentation](modeling_align.py_docs.md)

### `text_projection`

Occurrences: 5

Context: ...gnModel):             init.xavier_uniform_(module.text_projection.weight)             init.zeros_(module.text_proje...

[View in documentation](modeling_align.py_docs.md)

### `to_seq_length`

Occurrences: 1

Context: ... mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case we just need t...

[View in documentation](modeling_align.py_docs.md)

### `to_tuple`

Occurrences: 2

Context: ...elOutputWithPoolingAndNoAttention = None      def to_tuple(self) -> tuple[Any]:         return tuple(       ...

[View in documentation](modeling_align.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_align.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...tion_embeddings, config.hidden_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_align.py_docs.md)

### `token_type_ids`

Occurrences: 24

Context: ...     )         self.register_buffer(             "token_type_ids", torch.zeros(self.position_ids.size(), dtype=tor...

[View in documentation](modeling_align.py_docs.md)

### `torch`

Occurrences: 115

Context: ...s from typing import Any, Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_align.py_docs.md)

### `transformers`

Occurrences: 18

Context: ...(caption_loss + image_loss) / 2.0   # Copied from transformers.models.efficientnet.modeling_efficientnet.round_f...

[View in documentation](modeling_align.py_docs.md)

### `transformers.image_utils`

Occurrences: 2

Context: ...import AutoProcessor, AlignModel         >>> from transformers.image_utils import load_image          >>> model = AlignModel...

[View in documentation](modeling_align.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->AlignText class AlignTextIntermediate(...

[View in documentation](modeling_align.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput with Bert->AlignText class AlignTextOutput(nn.Mod...

[View in documentation](modeling_align.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPooler`

Occurrences: 1

Context: ...ns=all_self_attentions,         )   # Copied from transformers.models.bert.modeling_bert.BertPooler with Bert -> AlignText class AlignTextPooler(nn.M...

[View in documentation](modeling_align.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfOutput`

Occurrences: 1

Context: ...n_output,)         return outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->AlignText class AlignTextSelfOutput(nn...

[View in documentation](modeling_align.py_docs.md)

### `transformers.models.efficientnet.modeling_efficientnet.EfficientNetDepthwiseConv2d`

Occurrences: 1

Context: ...eatures)          return features   # Copied from transformers.models.efficientnet.modeling_efficientnet.EfficientNetDepthwiseConv2d with EfficientNet->AlignVision class AlignVisionD...

[View in documentation](modeling_align.py_docs.md)

### `transformers.models.efficientnet.modeling_efficientnet.EfficientNetDepthwiseLayer`

Occurrences: 1

Context: ...es)          return hidden_states   # Copied from transformers.models.efficientnet.modeling_efficientnet.EfficientNetDepthwiseLayer with EfficientNet->AlignVision class AlignVisionD...

[View in documentation](modeling_align.py_docs.md)

### `transformers.models.efficientnet.modeling_efficientnet.EfficientNetEmbeddings`

Occurrences: 1

Context: ...rrect[1], correct[0], correct[0])   # Copied from transformers.models.efficientnet.modeling_efficientnet.EfficientNetEmbeddings with EfficientNet->AlignVision class AlignVisionE...

[View in documentation](modeling_align.py_docs.md)

### `transformers.models.efficientnet.modeling_efficientnet.EfficientNetExpansionLayer`

Occurrences: 1

Context: ...ding_mode=padding_mode,         )   # Copied from transformers.models.efficientnet.modeling_efficientnet.EfficientNetExpansionLayer with EfficientNet->AlignVision class AlignVisionE...

[View in documentation](modeling_align.py_docs.md)

### `transformers.models.efficientnet.modeling_efficientnet.EfficientNetSqueezeExciteLayer`

Occurrences: 1

Context: ...es)          return hidden_states   # Copied from transformers.models.efficientnet.modeling_efficientnet.EfficientNetSqueezeExciteLayer with EfficientNet->AlignVision class AlignVisionS...

[View in documentation](modeling_align.py_docs.md)

### `transformers.models.efficientnet.modeling_efficientnet.correct_pad`

Occurrences: 1

Context: ... divisor      return int(new_dim)   # Copied from transformers.models.efficientnet.modeling_efficientnet.correct_pad def correct_pad(kernel_size: Union[int, tuple], a...

[View in documentation](modeling_align.py_docs.md)

### `transformers.models.efficientnet.modeling_efficientnet.round_filters`

Occurrences: 1

Context: ...(caption_loss + image_loss) / 2.0   # Copied from transformers.models.efficientnet.modeling_efficientnet.round_filters with EfficientNet->AlignVision def round_filters(...

[View in documentation](modeling_align.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_align.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Any, Optional, Union  import torch from to...

[View in documentation](modeling_align.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_align.py_docs.md)

### `value_states`

Occurrences: 2

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.value(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_align.py_docs.md)

### `vision_config`

Occurrences: 6

Context: ..."             )          if not isinstance(config.vision_config, AlignVisionConfig):             raise TypeError(...

[View in documentation](modeling_align.py_docs.md)

### `vision_model`

Occurrences: 4

Context: ...mbeddings(self) -> nn.Module:         return self.vision_model.embeddings.convolution      @can_return_tuple    ...

[View in documentation](modeling_align.py_docs.md)

### `vision_model_output`

Occurrences: 4

Context: ...        The output of the [`AlignTextModel`].     vision_model_output (`BaseModelOutputWithPoolingAndNoAttention`):    ...

[View in documentation](modeling_align.py_docs.md)

### `vision_outputs`

Occurrences: 5

Context: ...t_image_features(**inputs)         ```"""         vision_outputs = self.vision_model(pixel_values=pixel_values)   ...

[View in documentation](modeling_align.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_align.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_align.py_docs.md)

### `width_coefficient`

Occurrences: 1

Context: ...= config.depth_divisor     num_channels *= config.width_coefficient     new_dim = max(divisor, int(num_channels + div...

[View in documentation](modeling_align.py_docs.md)

### `with_projection`

Occurrences: 2

Context: ...ptional* returned when model is initialized with `with_projection=True`):         The image embeddings obtained by ...

[View in documentation](modeling_align.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_align.py_docs.md)

### `word_embeddings`

Occurrences: 4

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_align.py_docs.md)

### `xavier_uniform_`

Occurrences: 1

Context: ... isinstance(module, AlignModel):             init.xavier_uniform_(module.text_projection.weight)             init.z...

[View in documentation](modeling_align.py_docs.md)

