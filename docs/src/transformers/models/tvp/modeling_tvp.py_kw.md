# Keywords: modeling_tvp.py

**File**: `src/transformers/models/tvp/modeling_tvp.py`
**Keywords extracted**: 225

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_tvp.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...import torch         >>> from transformers import AutoConfig, AutoTokenizer, TvpModel          >>> model = Tvp...

[View in documentation](modeling_tvp.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...         >>> from transformers import AutoConfig, AutoTokenizer, TvpModel          >>> model = TvpModel.from_pret...

[View in documentation](modeling_tvp.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling, ModelOutput from ......

[View in documentation](modeling_tvp.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 3

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPooling, ModelOutput from ...modeling_utils import PreTra...

[View in documentation](modeling_tvp.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->Tvp class TvpIntermediate(nn.Module): ...

[View in documentation](modeling_tvp.py_docs.md)

### `BertPooler`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPooler with Bert->Tvp class TvpPooler(nn.Module):     de...

[View in documentation](modeling_tvp.py_docs.md)

### `FloatTensor`

Occurrences: 13

Context: ...ingOutput(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `retu...

[View in documentation](modeling_tvp.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_tvp.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... # Copyright 2023 The Intel AIA Team Authors, and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_tvp.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ... config.hidden_size)         self.layer_norm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)   ...

[View in documentation](modeling_tvp.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         pixel_values: Optional[torch.Flo...

[View in documentation](modeling_tvp.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...port BaseModelOutput, BaseModelOutputWithPooling, ModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_tvp.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([TvpEncodeLayer(config) for _ in range(config.num...

[View in documentation](modeling_tvp.py_docs.md)

### `Optional`

Occurrences: 23

Context: ...m dataclasses import dataclass from typing import Optional  import torch from torch import nn  from ... impo...

[View in documentation](modeling_tvp.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ooling, ModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_tvp.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch TVP Model"""  import math from dataclasses import...

[View in documentation](modeling_tvp.py_docs.md)

### `TvpAttention`

Occurrences: 2

Context: ...out(embeddings)         return embeddings   class TvpAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_tvp.py_docs.md)

### `TvpConfig`

Occurrences: 2

Context: ...port load_backbone from .configuration_tvp import TvpConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modeling_tvp.py_docs.md)

### `TvpEncodeLayer`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class TvpEncodeLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_tvp.py_docs.md)

### `TvpEncoder`

Occurrences: 2

Context: ...output,) + outputs         return outputs   class TvpEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_tvp.py_docs.md)

### `TvpForVideoGrounding`

Occurrences: 5

Context: ...:     """     This class computes the losses for `TvpForVideoGrounding`. The process happens in two steps: 1) we compute...

[View in documentation](modeling_tvp.py_docs.md)

### `TvpFrameDownPadPrompter`

Occurrences: 2

Context: ...           init.normal_(module.pad_right)   class TvpFrameDownPadPrompter(nn.Module):     """     Pad frames extracted from...

[View in documentation](modeling_tvp.py_docs.md)

### `TvpFramePadPrompter`

Occurrences: 2

Context: ...values.dtype)         return pixel_values   class TvpFramePadPrompter(nn.Module):     """     Pad frames extracted from...

[View in documentation](modeling_tvp.py_docs.md)

### `TvpIntermediate`

Occurrences: 2

Context: ...deling_bert.BertIntermediate with Bert->Tvp class TvpIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_tvp.py_docs.md)

### `TvpLoss`

Occurrences: 2

Context: ...nal[tuple[torch.FloatTensor, ...]] = None   class TvpLoss(nn.Module):     """     This class computes the l...

[View in documentation](modeling_tvp.py_docs.md)

### `TvpModel`

Occurrences: 6

Context: ..._(module.bias, 0)         elif isinstance(module, TvpModel):             init.normal_(module.text_prompt)   ...

[View in documentation](modeling_tvp.py_docs.md)

### `TvpOutputLayer`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class TvpOutputLayer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_tvp.py_docs.md)

### `TvpPooler`

Occurrences: 2

Context: ...ert.modeling_bert.BertPooler with Bert->Tvp class TvpPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_tvp.py_docs.md)

### `TvpPreTrainedModel`

Occurrences: 4

Context: ...     return pooled_output   @auto_docstring class TvpPreTrainedModel(PreTrainedModel):     config: TvpConfig     base_...

[View in documentation](modeling_tvp.py_docs.md)

### `TvpTextInputEmbeddings`

Occurrences: 2

Context: ...out(embeddings)         return embeddings   class TvpTextInputEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_tvp.py_docs.md)

### `TvpVideoGroundingHead`

Occurrences: 2

Context: ...ons=encoder_outputs.attentions,         )   class TvpVideoGroundingHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_tvp.py_docs.md)

### `TvpVideoGroundingOutput`

Occurrences: 2

Context: ...gger(__name__)   @dataclass @auto_docstring class TvpVideoGroundingOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_tvp.py_docs.md)

### `TvpVisionModel`

Occurrences: 2

Context: ...            )          return losses_dict   class TvpVisionModel(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_tvp.py_docs.md)

### `TvpVisualInputEmbedding`

Occurrences: 2

Context: ...ermute(0, 1, 3, 4, 2)         return grid   class TvpVisualInputEmbedding(nn.Module):     """     Takes input of both image...

[View in documentation](modeling_tvp.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ... loss not in self.loss_map:                 raise ValueError(f"Loss {loss} not supported")          self.losse...

[View in documentation](modeling_tvp.py_docs.md)

### `__init__`

Occurrences: 30

Context: ...of all the losses to be applied.     """      def __init__(self, losses):         super().__init__()        ...

[View in documentation](modeling_tvp.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module: nn.Module):         """Initialize t...

[View in documentation](modeling_tvp.py_docs.md)

### `_reshape`

Occurrences: 4

Context: ...= nn.Dropout(config.hidden_dropout_prob)      def _reshape(self, tensor: torch.Tensor, sequence_length: int,...

[View in documentation](modeling_tvp.py_docs.md)

### `add_2d_positional_embeddings`

Occurrences: 2

Context: ...th, hidden_dim)         return embedding      def add_2d_positional_embeddings(self, grid, interpolate_pos_encoding: bool = Fals...

[View in documentation](modeling_tvp.py_docs.md)

### `align_corners`

Occurrences: 2

Context: ...(h0, w0),             mode="bicubic",             align_corners=False,         )         embedding = embedding.pe...

[View in documentation](modeling_tvp.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...         )         all_hidden_states = ()         all_attentions = ()          for i, layer_module in enumerate(se...

[View in documentation](modeling_tvp.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_tvp.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...elf.config.output_hidden_states         )         all_hidden_states = ()         all_attentions = ()          for i, ...

[View in documentation](modeling_tvp.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_tvp.py_docs.md)

### `attention_mask`

Occurrences: 23

Context: ...ard(         self,         hidden_states,         attention_mask=None,         output_attentions: Optional[bool] =...

[View in documentation](modeling_tvp.py_docs.md)

### `attention_output`

Occurrences: 3

Context: ...t_attentions=output_attentions,         )         attention_output = self_attention_outputs[0]         outputs = sel...

[View in documentation](modeling_tvp.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_tvp.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...ze)         self.attn_dropout = nn.Dropout(config.attention_probs_dropout_prob)          self.dense = nn.Linear(config.hidden_si...

[View in documentation](modeling_tvp.py_docs.md)

### `attention_scores`

Occurrences: 6

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_tvp.py_docs.md)

### `attn_dropout`

Occurrences: 2

Context: ...fig.hidden_size, self.all_head_size)         self.attn_dropout = nn.Dropout(config.attention_probs_dropout_prob)...

[View in documentation](modeling_tvp.py_docs.md)

### `attn_output`

Occurrences: 13

Context: ...obs = self.attn_dropout(attention_probs)          attn_output = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_tvp.py_docs.md)

### `auto_docstring`

Occurrences: 7

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from ...utils.backbone_utils import load...

[View in documentation](modeling_tvp.py_docs.md)

### `backbone_config`

Occurrences: 2

Context: ...ckbone = load_backbone(config)          if config.backbone_config is not None:             in_channels = config.bac...

[View in documentation](modeling_tvp.py_docs.md)

### `backbone_utils`

Occurrences: 1

Context: ...tils import auto_docstring, logging from ...utils.backbone_utils import load_backbone from .configuration_tvp impo...

[View in documentation](modeling_tvp.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...Model(PreTrainedModel):     config: TvpConfig     base_model_prefix = "model"     input_modalities = ["video", "text"...

[View in documentation](modeling_tvp.py_docs.md)

### `base_size`

Occurrences: 3

Context: ...apply = config.visual_prompter_apply         self.base_size = config.max_img_size - config.visual_prompt_size...

[View in documentation](modeling_tvp.py_docs.md)

### `batch_size`

Occurrences: 36

Context: ...nding.     logits (`torch.FloatTensor` of shape `(batch_size, 2)`):         Contains start_time/duration and e...

[View in documentation](modeling_tvp.py_docs.md)

### `candidates_end_time`

Occurrences: 9

Context: ...elf, start_time, end_time, candidates_start_time, candidates_end_time, duration):         """         Measure the inter...

[View in documentation](modeling_tvp.py_docs.md)

### `candidates_start_time`

Occurrences: 9

Context: ...ses      def loss_iou(self, start_time, end_time, candidates_start_time, candidates_end_time, duration):         """     ...

[View in documentation](modeling_tvp.py_docs.md)

### `col_position_embeddings`

Occurrences: 7

Context: ...tion_embeddings, config.hidden_size)         self.col_position_embeddings = nn.Embedding(config.max_grid_col_position_embed...

[View in documentation](modeling_tvp.py_docs.md)

### `col_position_ids`

Occurrences: 2

Context: ....max_grid_col_position_embeddings, width)         col_position_ids = torch.arange(row_width, dtype=torch.long, devic...

[View in documentation](modeling_tvp.py_docs.md)

### `col_shape`

Occurrences: 3

Context: ...             grid + col_position_embeddings.view(*col_shape): (batch_size, *, height, width, hidden_dim)     ...

[View in documentation](modeling_tvp.py_docs.md)

### `computes`

Occurrences: 1

Context: ... class TvpLoss(nn.Module):     """     This class computes the losses for `TvpForVideoGrounding`. The proces...

[View in documentation](modeling_tvp.py_docs.md)

### `configuration_tvp`

Occurrences: 1

Context: .....utils.backbone_utils import load_backbone from .configuration_tvp import TvpConfig   logger = logging.get_logger(__...

[View in documentation](modeling_tvp.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...d": TvpFramePadPrompter, }   @auto_docstring(     custom_intro="""     The bare Tvp Model transformer outputting...

[View in documentation](modeling_tvp.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...TVP Model"""  import math from dataclasses import dataclass from typing import Optional  import torch from to...

[View in documentation](modeling_tvp.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...icense. """PyTorch TVP Model"""  import math from dataclasses import dataclass from typing import Optional  imp...

[View in documentation](modeling_tvp.py_docs.md)

### `distance_diff`

Occurrences: 2

Context: ...div(torch.add(start_time, end_time), 2.0)         distance_diff = torch.div(             torch.max(mid_candidates...

[View in documentation](modeling_tvp.py_docs.md)

### `distance_loss_weight`

Occurrences: 1

Context: ...   loss_dict["iou"]                 + self.config.distance_loss_weight * loss_dict["distance"]                 + self.co...

[View in documentation](modeling_tvp.py_docs.md)

### `duration_candidates`

Occurrences: 2

Context: ...e the difference of duration.         """         duration_candidates = torch.sub(candidates_end_time, candidates_start...

[View in documentation](modeling_tvp.py_docs.md)

### `duration_diff`

Occurrences: 4

Context: ...ndtruth = torch.sub(end_time, start_time)         duration_diff = torch.square(torch.div(torch.sub(duration_candi...

[View in documentation](modeling_tvp.py_docs.md)

### `duration_groundtruth`

Occurrences: 2

Context: ...ndidates_end_time, candidates_start_time)         duration_groundtruth = torch.sub(end_time, start_time)         duratio...

[View in documentation](modeling_tvp.py_docs.md)

### `duration_loss_weight`

Occurrences: 1

Context: ...ss_dict["distance"]                 + self.config.duration_loss_weight * loss_dict["duration"]             )         if ...

[View in documentation](modeling_tvp.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...th + visual_sequence_length, hidden_size)         embedding_output = torch.cat([text_prompt, text_embedding_output, ...

[View in documentation](modeling_tvp.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_tvp.py_docs.md)

### `encoder_outputs`

Occurrences: 6

Context: ...output, visual_embedding_output], dim=1)          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_tvp.py_docs.md)

### `end_time`

Occurrences: 10

Context: ...e, 2)`):         Contains start_time/duration and end_time/duration. It is the time slot of the videos corre...

[View in documentation](modeling_tvp.py_docs.md)

### `fan_out`

Occurrences: 1

Context: ...        init.kaiming_normal_(module.weight, mode="fan_out", nonlinearity="relu")             if module.bias...

[View in documentation](modeling_tvp.py_docs.md)

### `feature_maps`

Occurrences: 1

Context: ... grid_feat_outputs = self.backbone(pixel_values)["feature_maps"][0]         grid = self.grid_encoder_conv(grid_f...

[View in documentation](modeling_tvp.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_tvp.py_docs.md)

### `forward`

Occurrences: 15

Context: ...p(min=0.4)          return duration_diff      def forward(self, logits, labels):         """         This p...

[View in documentation](modeling_tvp.py_docs.md)

### `frame_num`

Occurrences: 3

Context: ...mpt_size = config.visual_prompt_size         self.frame_num = config.frame_num         self.max_img_size = co...

[View in documentation](modeling_tvp.py_docs.md)

### `from`

Occurrences: 21

Context: ...the License. """PyTorch TVP Model"""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_tvp.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...Tokenizer, TvpModel          >>> model = TvpModel.from_pretrained("Jiqing/tiny-random-tvp")          >>> tokenizer ...

[View in documentation](modeling_tvp.py_docs.md)

### `from_seq_length`

Occurrences: 1

Context: ... a self-attention mask of dimensions [batch_size, from_seq_length, to_seq_length]             # ourselves in which ...

[View in documentation](modeling_tvp.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...e to all heads.             attention_mask = self.get_extended_attention_mask(attention_mask, input_ids.size()).to(input_ids.de...

[View in documentation](modeling_tvp.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ..._type](config)          self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_tvp.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...iguration_tvp import TvpConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring class TvpV...

[View in documentation](modeling_tvp.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_tvp.py_docs.md)

### `grid_encoder_conv`

Occurrences: 2

Context: ...eError("Backbone config not found")          self.grid_encoder_conv = nn.Conv2d(             in_channels,            ...

[View in documentation](modeling_tvp.py_docs.md)

### `grid_feat_outputs`

Occurrences: 2

Context: ... num_frames, num_channels, height, width)         grid_feat_outputs = self.backbone(pixel_values)["feature_maps"][0] ...

[View in documentation](modeling_tvp.py_docs.md)

### `height`

Occurrences: 36

Context: ...s):         batch_size, num_frames, num_channels, height, width = pixel_values.shape         # (batch_size...

[View in documentation](modeling_tvp.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_tvp.py_docs.md)

### `hidden_dim`

Occurrences: 12

Context: ...g = embedding.permute(0, 3, 1, 2)  # (batch_size, hidden_dim, height, width)         embedding = nn.functional...

[View in documentation](modeling_tvp.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)         self.max_grid_row_position_embeddings = ...

[View in documentation](modeling_tvp.py_docs.md)

### `hidden_size`

Occurrences: 34

Context: ...one, "config") and hasattr(self.backbone.config, "hidden_size"):             in_channels = self.backbone.config...

[View in documentation](modeling_tvp.py_docs.md)

### `hidden_sizes`

Occurrences: 3

Context: ...             in_channels = config.backbone_config.hidden_sizes[-1]         elif hasattr(self.backbone, "config")...

[View in documentation](modeling_tvp.py_docs.md)

### `hidden_states`

Occurrences: 37

Context: ...   logits: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor, ...]] = None  ...

[View in documentation](modeling_tvp.py_docs.md)

### `in_channels`

Occurrences: 4

Context: ...f config.backbone_config is not None:             in_channels = config.backbone_config.hidden_sizes[-1]        ...

[View in documentation](modeling_tvp.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_tvp.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)         elif isinstance(module, nn.LayerNorm):  ...

[View in documentation](modeling_tvp.py_docs.md)

### `input_ids`

Occurrences: 15

Context: ...onfig.hidden_dropout_prob)      def forward(self, input_ids=None, token_type_ids=None, position_ids=None, inp...

[View in documentation](modeling_tvp.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...ig: TvpConfig     base_model_prefix = "model"     input_modalities = ["video", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_tvp.py_docs.md)

### `input_shape`

Occurrences: 5

Context: ...e):         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_tvp.py_docs.md)

### `input_tensor`

Occurrences: 2

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_tvp.py_docs.md)

### `inputs_embeds`

Occurrences: 6

Context: ...ids=None, token_type_ids=None, position_ids=None, inputs_embeds=None):         if input_ids is not None:         ...

[View in documentation](modeling_tvp.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_tvp.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...attentions if we output attention weights         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_tvp.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_tvp.py_docs.md)

### `interpolate_pad_encoding`

Occurrences: 6

Context: ...               ]             )         )      def interpolate_pad_encoding(self, prompt: torch.Tensor, height: int, width: i...

[View in documentation](modeling_tvp.py_docs.md)

### `interpolate_pos_encoding`

Occurrences: 16

Context: ... config.max_grid_col_position_embeddings      def interpolate_pos_encoding(self, embedding: torch.Tensor, height: int, width...

[View in documentation](modeling_tvp.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv2d):             init.kaiming_normal_(module.weight, mode="fan_out", nonlinearity="relu...

[View in documentation](modeling_tvp.py_docs.md)

### `kernel_size`

Occurrences: 2

Context: ...nels,             config.hidden_size,             kernel_size=3,             stride=1,             padding=1,  ...

[View in documentation](modeling_tvp.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...query_layer, sequence_length, batch_size)         key_layer = self._reshape(mixed_key_layer, sequence_length,...

[View in documentation](modeling_tvp.py_docs.md)

### `last_hidden_state`

Occurrences: 9

Context: ...ons)          return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_tvp.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ... = ()         all_attentions = ()          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_tvp.py_docs.md)

### `layer_norm`

Occurrences: 8

Context: ... nn.Embedding(1, config.hidden_size)         self.layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_tvp.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_tvp.py_docs.md)

### `layer_output`

Occurrences: 2

Context: ...put = self.intermediate(attention_output)         layer_output = self.output(intermediate_output, attention_outp...

[View in documentation](modeling_tvp.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(hidden_states, attention_mask, out...

[View in documentation](modeling_tvp.py_docs.md)

### `load_backbone`

Occurrences: 2

Context: ...ring, logging from ...utils.backbone_utils import load_backbone from .configuration_tvp import TvpConfig   logger...

[View in documentation](modeling_tvp.py_docs.md)

### `loss_dict`

Occurrences: 4

Context: ...            criterion.to(self.device)             loss_dict = criterion(logits, labels)             loss = ( ...

[View in documentation](modeling_tvp.py_docs.md)

### `loss_distance`

Occurrences: 2

Context: ...iou": self.loss_iou,             "distance": self.loss_distance,             "duration": self.loss_duration,     ...

[View in documentation](modeling_tvp.py_docs.md)

### `loss_duration`

Occurrences: 2

Context: ... self.loss_distance,             "duration": self.loss_duration,         }         for loss in losses:           ...

[View in documentation](modeling_tvp.py_docs.md)

### `loss_iou`

Occurrences: 2

Context: ...        self.loss_map = {             "iou": self.loss_iou,             "distance": self.loss_distance,     ...

[View in documentation](modeling_tvp.py_docs.md)

### `loss_map`

Occurrences: 3

Context: ... losses):         super().__init__()         self.loss_map = {             "iou": self.loss_iou,            ...

[View in documentation](modeling_tvp.py_docs.md)

### `losses_dict`

Occurrences: 3

Context: ...[:, 0].float(), candidates[:, 1].float()          losses_dict = {}         for loss in self.losses:            ...

[View in documentation](modeling_tvp.py_docs.md)

### `math`

Occurrences: 2

Context: ...nder the License. """PyTorch TVP Model"""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_tvp.py_docs.md)

### `max_grid_col_position_embeddings`

Occurrences: 7

Context: ...elf.col_position_embeddings = nn.Embedding(config.max_grid_col_position_embeddings, config.hidden_size)         self.token_type_embe...

[View in documentation](modeling_tvp.py_docs.md)

### `max_grid_row_position_embeddings`

Occurrences: 7

Context: ...elf.row_position_embeddings = nn.Embedding(config.max_grid_row_position_embeddings, config.hidden_size)         self.col_position_em...

[View in documentation](modeling_tvp.py_docs.md)

### `max_img_size`

Occurrences: 23

Context: ...   self.frame_num = config.frame_num         self.max_img_size = config.max_img_size         self.visual_prompte...

[View in documentation](modeling_tvp.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)         self.row_position_em...

[View in documentation](modeling_tvp.py_docs.md)

### `mid_candidates`

Occurrences: 3

Context: ...e the distance of mid points.         """         mid_candidates = torch.div(torch.add(candidates_start_time, cand...

[View in documentation](modeling_tvp.py_docs.md)

### `mid_groundtruth`

Occurrences: 3

Context: ...es_start_time, candidates_end_time), 2.0)         mid_groundtruth = torch.div(torch.add(start_time, end_time), 2.0)...

[View in documentation](modeling_tvp.py_docs.md)

### `mixed_key_layer`

Occurrences: 2

Context: ..._query_layer = self.query(hidden_states)          mixed_key_layer = self.key(hidden_states)         mixed_value_lay...

[View in documentation](modeling_tvp.py_docs.md)

### `mixed_query_layer`

Occurrences: 2

Context: ...sequence_length = hidden_states.shape[:2]         mixed_query_layer = self.query(hidden_states)          mixed_key_la...

[View in documentation](modeling_tvp.py_docs.md)

### `mixed_value_layer`

Occurrences: 2

Context: ...mixed_key_layer = self.key(hidden_states)         mixed_value_layer = self.value(hidden_states)          query_layer ...

[View in documentation](modeling_tvp.py_docs.md)

### `modeling_bert`

Occurrences: 2

Context: ... outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->Tvp class TvpIntermed...

[View in documentation](modeling_tvp.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_tvp.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPoolin...

[View in documentation](modeling_tvp.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ..., BaseModelOutputWithPooling, ModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_tvp.py_docs.md)

### `new_channel`

Occurrences: 2

Context: ... = nn.functional.relu(grid, inplace=True)         new_channel, new_height, new_width = grid.shape[-3:]         ...

[View in documentation](modeling_tvp.py_docs.md)

### `new_height`

Occurrences: 2

Context: ...nal.relu(grid, inplace=True)         new_channel, new_height, new_width = grid.shape[-3:]         # (batch_siz...

[View in documentation](modeling_tvp.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...           visual_attention_mask = attention_mask.new_ones(visual_embedding_output.shape[:2])             pt...

[View in documentation](modeling_tvp.py_docs.md)

### `new_width`

Occurrences: 2

Context: ...d, inplace=True)         new_channel, new_height, new_width = grid.shape[-3:]         # (batch_size, num_fram...

[View in documentation](modeling_tvp.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module: nn.Module):...

[View in documentation](modeling_tvp.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_tvp.py_docs.md)

### `num_channels`

Occurrences: 10

Context: ...f, pixel_values):         batch_size, num_frames, num_channels, height, width = pixel_values.shape         # (ba...

[View in documentation](modeling_tvp.py_docs.md)

### `num_frames`

Occurrences: 20

Context: ... forward(self, pixel_values):         batch_size, num_frames, num_channels, height, width = pixel_values.shape...

[View in documentation](modeling_tvp.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`.     ...

[View in documentation](modeling_tvp.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...ist([TvpEncodeLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_tvp.py_docs.md)

### `output_attentions`

Occurrences: 22

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` is passed or when `config.output_attentions...

[View in documentation](modeling_tvp.py_docs.md)

### `output_hidden_states`

Occurrences: 15

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_tvp.py_docs.md)

### `pad_down`

Occurrences: 6

Context: ...ormal_(module.pad_up)         if hasattr(module, "pad_down"):             init.normal_(module.pad_down)     ...

[View in documentation](modeling_tvp.py_docs.md)

### `pad_left`

Occurrences: 4

Context: ...mal_(module.pad_down)         if hasattr(module, "pad_left"):             init.normal_(module.pad_left)     ...

[View in documentation](modeling_tvp.py_docs.md)

### `pad_right`

Occurrences: 4

Context: ...mal_(module.pad_left)         if hasattr(module, "pad_right"):             init.normal_(module.pad_right)   c...

[View in documentation](modeling_tvp.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_tvp.py_docs.md)

### `pad_up`

Occurrences: 4

Context: ...t.zeros_(module.bias)         if hasattr(module, "pad_up"):             init.normal_(module.pad_up)       ...

[View in documentation](modeling_tvp.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_tvp.py_docs.md)

### `pixel_values`

Occurrences: 37

Context: ...     bias=False,         )      def forward(self, pixel_values):         batch_size, num_frames, num_channels, h...

[View in documentation](modeling_tvp.py_docs.md)

### `pooled_output`

Occurrences: 9

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_tvp.py_docs.md)

### `pooler_output`

Occurrences: 5

Context: ... last_hidden_state=last_hidden_state,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_tvp.py_docs.md)

### `position_embeddings`

Occurrences: 5

Context: ...nit__()         # sequence embedding         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_tvp.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...orward(self, input_ids=None, token_type_ids=None, position_ids=None, inputs_embeds=None):         if input_ids i...

[View in documentation](modeling_tvp.py_docs.md)

### `positional_embeddings`

Occurrences: 3

Context: ...# (batch_size, height, width, hidden_dim)         positional_embeddings = row_position_embeddings + col_position_embeddin...

[View in documentation](modeling_tvp.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...onfig.visual_prompter_type](config)          self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_tvp.py_docs.md)

### `prompt_height`

Occurrences: 2

Context: ...ax_img_size          batch, num_frames, channels, prompt_height, prompt_width = prompt.shape          # reshaping...

[View in documentation](modeling_tvp.py_docs.md)

### `prompt_width`

Occurrences: 2

Context: ...      batch, num_frames, channels, prompt_height, prompt_width = prompt.shape          # reshaping the batch and...

[View in documentation](modeling_tvp.py_docs.md)

### `pt_mask`

Occurrences: 2

Context: ...es(visual_embedding_output.shape[:2])             pt_mask = torch.ones(attention_mask.shape[0], 10).to(    ...

[View in documentation](modeling_tvp.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ..._value_layer = self.value(hidden_states)          query_layer = self._reshape(mixed_query_layer, sequence_lengt...

[View in documentation](modeling_tvp.py_docs.md)

### `return_dict`

Occurrences: 23

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ):         return_dic...

[View in documentation](modeling_tvp.py_docs.md)

### `return_loss`

Occurrences: 1

Context: ...nsor` of shape `(1,)`, *optional*, returned when `return_loss` is `True`):         Temporal-Distance IoU loss f...

[View in documentation](modeling_tvp.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...xt_inputs = tokenizer("This is an example input", return_tensors="pt")         >>> output = model(text_inputs.inpu...

[View in documentation](modeling_tvp.py_docs.md)

### `row_height`

Occurrences: 3

Context: ... position embeddings         # (height, )         row_height = min(self.max_grid_row_position_embeddings, heig...

[View in documentation](modeling_tvp.py_docs.md)

### `row_position_embeddings`

Occurrences: 6

Context: ...tion_embeddings, config.hidden_size)         self.row_position_embeddings = nn.Embedding(config.max_grid_row_position_embed...

[View in documentation](modeling_tvp.py_docs.md)

### `row_position_ids`

Occurrences: 2

Context: ...max_grid_row_position_embeddings, height)         row_position_ids = torch.arange(row_height, dtype=torch.long, devi...

[View in documentation](modeling_tvp.py_docs.md)

### `row_shape`

Occurrences: 2

Context: ...row_position_embeddings(row_position_ids)         row_shape = (1,) * (len(grid.shape) - 3) + (row_height, 1, ...

[View in documentation](modeling_tvp.py_docs.md)

### `row_width`

Occurrences: 3

Context: ...    # add column-wise position embeddings         row_width = min(self.max_grid_col_position_embeddings, widt...

[View in documentation](modeling_tvp.py_docs.md)

### `scale_factor`

Occurrences: 2

Context: ...l.interpolate(             embedding,             scale_factor=(h0, w0),             mode="bicubic",            ...

[View in documentation](modeling_tvp.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...attentions: Optional[bool] = None,     ):         self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_tvp.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]         device = input_ids.devic...

[View in documentation](modeling_tvp.py_docs.md)

### `sequence_length`

Occurrences: 11

Context: ...for each layer) of shape `(batch_size, num_heads, sequence_length,         sequence_length)`.     """      loss: Op...

[View in documentation](modeling_tvp.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_tvp.py_docs.md)

### `start_point`

Occurrences: 2

Context: ...ce=pixel_values.device,             )             start_point = self.max_img_size - self.visual_prompt_size    ...

[View in documentation](modeling_tvp.py_docs.md)

### `start_time`

Occurrences: 10

Context: ...or` of shape `(batch_size, 2)`):         Contains start_time/duration and end_time/duration. It is the time sl...

[View in documentation](modeling_tvp.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...del"     input_modalities = ["video", "text"]     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_tvp.py_docs.md)

### `text_embedding_output`

Occurrences: 3

Context: ...batch_size, sequence_length, hidden_size)         text_embedding_output = self.embeddings(input_ids=input_ids)         # ...

[View in documentation](modeling_tvp.py_docs.md)

### `text_inputs`

Occurrences: 6

Context: ...alues = torch.rand(1, 1, 3, 448, 448)         >>> text_inputs = tokenizer("This is an example input", return_te...

[View in documentation](modeling_tvp.py_docs.md)

### `text_prompt`

Occurrences: 5

Context: ...odule, TvpModel):             init.normal_(module.text_prompt)          if isinstance(module, nn.Linear) and mo...

[View in documentation](modeling_tvp.py_docs.md)

### `to_seq_length`

Occurrences: 1

Context: ... mask of dimensions [batch_size, from_seq_length, to_seq_length]             # ourselves in which case we just ne...

[View in documentation](modeling_tvp.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_tvp.py_docs.md)

### `token_type_embeddings`

Occurrences: 8

Context: ...tion_embeddings, config.hidden_size)         self.token_type_embeddings = nn.Embedding(1, config.hidden_size)         sel...

[View in documentation](modeling_tvp.py_docs.md)

### `token_type_ids`

Occurrences: 6

Context: ...e          # image token type embeddings.         token_type_ids = torch.zeros(visual_tokens_shape, dtype=torch.lo...

[View in documentation](modeling_tvp.py_docs.md)

### `torch`

Occurrences: 82

Context: ...ort dataclass from typing import Optional  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_tvp.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...n_output,)         return outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with B...

[View in documentation](modeling_tvp.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...n_output,)         return outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->Tvp class TvpIntermediate(nn.Module): ...

[View in documentation](modeling_tvp.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPooler`

Occurrences: 1

Context: ...t_attentions else None,         )   # Copied from transformers.models.bert.modeling_bert.BertPooler with Bert->Tvp class TvpPooler(nn.Module):     de...

[View in documentation](modeling_tvp.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)         self.layer_norm = nn...

[View in documentation](modeling_tvp.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional  import torch from torch import n...

[View in documentation](modeling_tvp.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...d_key_layer, sequence_length, batch_size)         value_layer = self._reshape(mixed_value_layer, sequence_lengt...

[View in documentation](modeling_tvp.py_docs.md)

### `video_grounding_head`

Occurrences: 2

Context: ...       self.model = TvpModel(config)         self.video_grounding_head = TvpVideoGroundingHead(config)          self.pos...

[View in documentation](modeling_tvp.py_docs.md)

### `videos`

Occurrences: 6

Context: ...and end_time/duration. It is the time slot of the videos corresponding to the         input texts.     att...

[View in documentation](modeling_tvp.py_docs.md)

### `vision_model`

Occurrences: 2

Context: ...config)         self.config = config         self.vision_model = TvpVisionModel(config)         self.embeddings ...

[View in documentation](modeling_tvp.py_docs.md)

### `visual_attention_mask`

Occurrences: 2

Context: ... (batch_size, visual_sequence_length)             visual_attention_mask = attention_mask.new_ones(visual_embedding_output...

[View in documentation](modeling_tvp.py_docs.md)

### `visual_embedding_output`

Occurrences: 3

Context: ...ize, visual_sequence_length, hidden_size)         visual_embedding_output = self.visual_embeddings(             pixel_value...

[View in documentation](modeling_tvp.py_docs.md)

### `visual_embeddings`

Occurrences: 2

Context: ...ngs = TvpTextInputEmbeddings(config)         self.visual_embeddings = TvpVisualInputEmbedding(config)         self.en...

[View in documentation](modeling_tvp.py_docs.md)

### `visual_prompt_mask`

Occurrences: 5

Context: ... self.visual_prompter_apply != "add":             visual_prompt_mask = torch.ones(                 [self.max_img_size,...

[View in documentation](modeling_tvp.py_docs.md)

### `visual_prompt_size`

Occurrences: 12

Context: ...emove)")          super().__init__()         self.visual_prompt_size = config.visual_prompt_size         self.frame_nu...

[View in documentation](modeling_tvp.py_docs.md)

### `visual_prompter`

Occurrences: 2

Context: ...ust be in (framedownpad, framepad)")         self.visual_prompter = TVP_PROMPTER_CLASSES_MAPPING[config.visual_prom...

[View in documentation](modeling_tvp.py_docs.md)

### `visual_prompter_apply`

Occurrences: 15

Context: ...    def __init__(self, config):         if config.visual_prompter_apply not in ("add", "replace", "remove"):             ...

[View in documentation](modeling_tvp.py_docs.md)

### `visual_prompter_type`

Occurrences: 3

Context: ...out(config.hidden_dropout_prob)         if config.visual_prompter_type not in TVP_PROMPTER_CLASSES_MAPPING:             ...

[View in documentation](modeling_tvp.py_docs.md)

### `visual_sequence_length`

Occurrences: 3

Context: ...dings(input_ids=input_ids)         # (batch_size, visual_sequence_length, hidden_size)         visual_embedding_output = s...

[View in documentation](modeling_tvp.py_docs.md)

### `visual_tokens`

Occurrences: 4

Context: ... (batch_size, height*width, num_channels)         visual_tokens = grid.view(batch_size, -1, num_channels)        ...

[View in documentation](modeling_tvp.py_docs.md)

### `visual_tokens_shape`

Occurrences: 2

Context: ...= grid.view(batch_size, -1, num_channels)         visual_tokens_shape = visual_tokens.shape[:-1]         device = visua...

[View in documentation](modeling_tvp.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_tvp.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_tvp.py_docs.md)

### `word_embeddings`

Occurrences: 4

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_tvp.py_docs.md)

