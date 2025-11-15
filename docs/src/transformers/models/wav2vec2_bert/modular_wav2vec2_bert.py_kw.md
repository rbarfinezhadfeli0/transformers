# Keywords: modular_wav2vec2_bert.py

**File**: `src/transformers/models/wav2vec2_bert/modular_wav2vec2_bert.py`
**Keywords extracted**: 233

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...integrations.deepspeed import is_deepspee...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `AttributeError`

Occurrences: 5

Context: ...  def freeze_feature_encoder(self):         raise AttributeError("Not needed for Wav2Vec2Bert")      def forward( ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     CausalLMOutput,     SequenceClassifierOutput...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ...]:         r"""         mask_time_indices (`torch.BoolTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 3

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `FloatTensor`

Occurrences: 3

Context: ...eq_lens`.     Args:         hidden_states (`torch.FloatTensor` of shape `(batch, seq_len, *)`):             The...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ..._4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `GroupNorm`

Occurrences: 1

Context: ...        elif isinstance(module, (nn.LayerNorm, nn.GroupNorm)):             init.zeros_(module.bias)          ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `LayerDrop`

Occurrences: 1

Context: ...dden_states + (hidden_states,)              # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `LayerNorm`

Occurrences: 12

Context: ...  super().__init__()         self.layer_norm = nn.LayerNorm(config.feature_projection_input_dim, eps=config.l...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `LongTensor`

Occurrences: 6

Context: ...lengths(         self, input_lengths: Union[torch.LongTensor, int], add_adapter: Optional[bool] = None     ): ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...t(config.hidden_dropout)         self.layers = nn.ModuleList([Wav2Vec2BertEncoderLayer(config) for _ in range(...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `Optional`

Occurrences: 42

Context: ...import math from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...   XVectorOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...rt (     BaseModelOutput,     CausalLMOutput,     SequenceClassifierOutput,     TokenClassifierOutput,     Wav2Vec2BaseModel...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...CausalLMOutput,     SequenceClassifierOutput,     TokenClassifierOutput,     Wav2Vec2BaseModelOutput,     XVectorOutput, ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...wise_kernel_size - 1) % 2 == 1:             raise ValueError("`config.conv_depthwise_kernel_size` should be a ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertAdapter`

Occurrences: 2

Context: ...attentions=all_self_attentions,         )   class Wav2Vec2BertAdapter(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertAdapterLayer`

Occurrences: 2

Context: ...r_norm = None         self.layers = nn.ModuleList(Wav2Vec2BertAdapterLayer(config) for _ in range(config.num_adapter_layers)...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertConfig`

Occurrences: 3

Context: ...ntion, ) from .configuration_wav2vec2_bert import Wav2Vec2BertConfig   logger = logging.get_logger(__name__)   _HIDDEN...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertConvolutionModule`

Occurrences: 2

Context: ...opout = nn.Dropout(config.hidden_dropout)   class Wav2Vec2BertConvolutionModule(nn.Module):     """Convolution block used in the ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertEncoder`

Occurrences: 2

Context: ...        return hidden_states, attn_weigts   class Wav2Vec2BertEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertEncoderLayer`

Occurrences: 2

Context: ...tes)          return hidden_states, probs   class Wav2Vec2BertEncoderLayer(GradientCheckpointingLayer):     """Conformer blo...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertFeatureProjection`

Occurrences: 3

Context: ...onformerRelPositionalEmbedding):     pass   class Wav2Vec2BertFeatureProjection(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertFeedForward`

Occurrences: 5

Context: ... return hidden_states, norm_hidden_states   class Wav2Vec2BertFeedForward(Wav2Vec2FeedForward):     def __init__(self, conf...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertForAudioFrameClassification`

Occurrences: 3

Context: ...          (Wav2Vec2BertForSequenceClassification, Wav2Vec2BertForAudioFrameClassification, Wav2Vec2BertForXVector),         ):             ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertForCTC`

Occurrences: 2

Context: ...ons=encoder_outputs.attentions,         )   class Wav2Vec2BertForCTC(Wav2Vec2ConformerForCTC):     def __init__(self, ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertForSequenceClassification`

Occurrences: 3

Context: ...elif isinstance(             module,             (Wav2Vec2BertForSequenceClassification, Wav2Vec2BertForAudioFrameClassification, Wav2Vec...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertForXVector`

Occurrences: 3

Context: ...ication, Wav2Vec2BertForAudioFrameClassification, Wav2Vec2BertForXVector),         ):             if hasattr(module, "laye...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertModel`

Occurrences: 3

Context: ....bias, a=-k, b=k)         elif isinstance(module, Wav2Vec2BertModel):             if hasattr(module, "masked_spec_emb...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertPreTrainedModel`

Occurrences: 4

Context: ...     return hidden_states   @auto_docstring class Wav2Vec2BertPreTrainedModel(PreTrainedModel):     config: Wav2Vec2BertConfig ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertRelPositionalEmbedding`

Occurrences: 2

Context: ...cached_rotary_positional_embedding = None   class Wav2Vec2BertRelPositionalEmbedding(Wav2Vec2ConformerRelPositionalEmbedding):     pas...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertRotaryPositionalEmbedding`

Occurrences: 2

Context: ...asked_fill(bool_mask, 0)      return mask   class Wav2Vec2BertRotaryPositionalEmbedding(Wav2Vec2ConformerRotaryPositionalEmbedding):     ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertSelfAttention`

Occurrences: 5

Context: ...nspose(1, 2)         return hidden_states   class Wav2Vec2BertSelfAttention(Wav2Vec2ConformerSelfAttention, nn.Module):     "...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `Wav2Vec2FeedForward`

Occurrences: 2

Context: ... logging from ..wav2vec2.modeling_wav2vec2 import Wav2Vec2FeedForward, Wav2Vec2ForSequenceClassification, Wav2Vec2Model...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `__init__`

Occurrences: 28

Context: ...2Vec2ConformerRotaryPositionalEmbedding):     def __init__(self, config):         nn.Module.__init__(self)  ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `_compute_new_attention_mask`

Occurrences: 3

Context: ...s.models.seamless_m4t_v2.modeling_seamless_m4t_v2._compute_new_attention_mask def _compute_new_attention_mask(hidden_states: to...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `_compute_sub_sample_lengths_from_attention_mask`

Occurrences: 2

Context: ...     self.stride = config.adapter_stride      def _compute_sub_sample_lengths_from_attention_mask(self, seq_lens):         if seq_lens is None:    ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `_conv_out_length`

Occurrences: 2

Context: ...add_adapter is None else add_adapter          def _conv_out_length(input_length, kernel_size, stride, padding):     ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 4

Context: ...normal_(module.weight)      # Ignore copy     def _get_feat_extract_output_lengths(         self, input_lengths: Union[torch.LongTen...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `_get_feature_vector_attention_mask`

Occurrences: 2

Context: ...         )          return input_lengths      def _get_feature_vector_attention_mask(         self, feature_vector_length: int, attent...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 2

Context: ...ed_module from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `act_fn`

Occurrences: 9

Context: ...2Vec2FeedForward):     def __init__(self, config, act_fn=None, hidden_size=None):         nn.Module.__init...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `activation_dropout`

Occurrences: 1

Context: ...    self.intermediate_dropout = nn.Dropout(config.activation_dropout)          self.intermediate_dense = nn.Linear(hid...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `adapter_act`

Occurrences: 1

Context: ...n = Wav2Vec2BertFeedForward(config, act_fn=config.adapter_act, hidden_size=embed_dim)      def forward(        ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `adapter_kernel_size`

Occurrences: 4

Context: ...nfig.layerdrop          self.kernel_size = config.adapter_kernel_size         self.stride = config.adapter_stride      ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `adapter_stride`

Occurrences: 3

Context: ....adapter_kernel_size         self.stride = config.adapter_stride      def _compute_sub_sample_lengths_from_attenti...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `add_adapter`

Occurrences: 10

Context: ...elf, input_lengths: Union[torch.LongTensor, int], add_adapter: Optional[bool] = None     ):         """        ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...s=False,         return_dict=True,     ):         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          conv...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...size)          self.dropout = nn.Dropout(p=config.attention_dropout)          if self.position_embeddings_type == "re...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `attention_mask`

Occurrences: 81

Context: ...nv_dropout)      def forward(self, hidden_states, attention_mask=None):         hidden_states = self.layer_norm(hi...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `attn_weights`

Occurrences: 1

Context: ...r         # encoder layer.         hidden_states, attn_weights = self.self_attn(             hidden_states,     ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `attn_weigts`

Occurrences: 2

Context: ..._layer_norm(hidden_states)         hidden_states, attn_weigts = self.self_attn(             hidden_states=hidde...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from ..wav2vec2.modeling_wav2vec2 import...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...TrainedModel):     config: Wav2Vec2BertConfig     base_model_prefix = "wav2vec2_bert"     main_input_name = "input_fe...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `batch_size`

Occurrences: 15

Context: ...tion mask of shape `(batch, seq_len)`     """     batch_size, mask_seq_len = hidden_states.shape[:2]      indi...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `bool_mask`

Occurrences: 2

Context: ...vice=seq_lens.device).expand(batch_size, -1)      bool_mask = indices >= seq_lens.unsqueeze(1).expand(-1, mas...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `cached_rotary_positional_embedding`

Occurrences: 1

Context: ...  self.cached_sequence_length = None         self.cached_rotary_positional_embedding = None   class Wav2Vec2BertRelPositionalEmbedding...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `cached_sequence_length`

Occurrences: 1

Context: ...v_freq", inv_freq, persistent=False)         self.cached_sequence_length = None         self.cached_rotary_positional_embe...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `conformer_conv_dropout`

Occurrences: 2

Context: ...       )         self.dropout = nn.Dropout(config.conformer_conv_dropout)      def forward(self, hidden_states, attention_...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `conv_attention_mask`

Occurrences: 5

Context: ...         output_attentions: bool = False,         conv_attention_mask: Optional[torch.Tensor] = None,     ):         # ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `conv_depthwise_kernel_size`

Occurrences: 3

Context: ...g):         super().__init__()         if (config.conv_depthwise_kernel_size - 1) % 2 == 1:             raise ValueError("`con...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `conv_module`

Occurrences: 2

Context: ...ig)          # Conformer Convolution         self.conv_module = Wav2Vec2BertConvolutionModule(config)          ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `ctc_loss`

Occurrences: 2

Context: ... labels.masked_select(labels_mask)              # ctc_loss doesn't support fp16             log_probs = nn.f...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `ctc_loss_reduction`

Occurrences: 1

Context: ...ken_id,                     reduction=self.config.ctc_loss_reduction,                     zero_infinity=self.config.ct...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `ctc_zero_infinity`

Occurrences: 1

Context: ...on,                     zero_infinity=self.config.ctc_zero_infinity,                 )          if not return_dict:  ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `depthwise_conv`

Occurrences: 3

Context: ...  )         self.glu = nn.GLU(dim=1)         self.depthwise_conv = nn.Conv1d(             config.hidden_size,     ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `depthwise_layer_norm`

Occurrences: 2

Context: ...,             bias=False,         )          self.depthwise_layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `distance_embedding`

Occurrences: 2

Context: ...ight_max_position_embeddings + 1             self.distance_embedding = nn.Embedding(num_positions, self.head_size)    ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `dropout_probability`

Occurrences: 2

Context: ...co/papers/1909.11556 for description)             dropout_probability = torch.rand([])              skip_the_layer = se...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `embed_dim`

Occurrences: 14

Context: ...self, config):         super().__init__()         embed_dim = config.hidden_size         dropout = config.att...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `embed_positions`

Occurrences: 5

Context: ...n_embeddings_type == "relative":             self.embed_positions = Wav2Vec2BertRelPositionalEmbedding(config)     ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ... attention_mask=attention_mask         )          encoder_outputs = self.encoder(             hidden_states,       ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `expand_padding_mask`

Occurrences: 2

Context: ...dden_states.shape[1], attention_mask)             expand_padding_mask = padding_mask.unsqueeze(-1).repeat(1, 1, hidden_...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `expanded_hidden_states`

Occurrences: 2

Context: ...0]          if self.intermediate_ffn:             expanded_hidden_states = self.intermediate_ffn(hidden_states)           ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `extract_features`

Occurrences: 4

Context: ...lf.config.use_return_dict          hidden_states, extract_features = self.feature_projection(input_features)        ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `feat_extract_output_lengths`

Occurrences: 2

Context: ...idden_states.std(dim=1)         else:             feat_extract_output_lengths = self._get_feat_extract_output_lengths(attention...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `feat_proj_dropout`

Occurrences: 1

Context: ...en_size)         self.dropout = nn.Dropout(config.feat_proj_dropout)      def forward(self, hidden_states):         #...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `feature_dim`

Occurrences: 8

Context: ...head attention output.         # (batch, seq_len, feature_dim) -> (batch, feature_dim, seq_len)         residua...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...tures], dim=-1)          output_embeddings = self.feature_extractor(statistic_pooling)         logits = self.classifi...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...config)         self.config = config         self.feature_projection = Wav2Vec2BertFeatureProjection(config)          ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `feature_projection_input_dim`

Occurrences: 2

Context: ..._()         self.layer_norm = nn.LayerNorm(config.feature_projection_input_dim, eps=config.layer_norm_eps)         self.projecti...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `feature_vector_length`

Occurrences: 2

Context: ..._get_feature_vector_attention_mask(         self, feature_vector_length: int, attention_mask: torch.LongTensor, add_adapt...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `ffn_layer_norm`

Occurrences: 2

Context: ...out(dropout)          # Feed-forward         self.ffn_layer_norm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...n2 = Wav2Vec2BertFeedForward(config)         self.final_layer_norm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `flattened_targets`

Occurrences: 2

Context: ... target_lengths = labels_mask.sum(-1)             flattened_targets = labels.masked_select(labels_mask)              ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `forward`

Occurrences: 15

Context: ...t = nn.Dropout(config.feat_proj_dropout)      def forward(self, hidden_states):         # non-projected hid...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `freeze_base_model`

Occurrences: 1

Context: ...buteError("Not needed for Wav2Vec2Bert")      def freeze_base_model(self):         """         Calling this function ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `freeze_feature_encoder`

Occurrences: 5

Context: ...inal processing         self.post_init()      def freeze_feature_encoder(self):         raise AttributeError("Not needed f...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...bert import Wav2Vec2BertConfig   logger = logging.get_logger(__name__)   _HIDDEN_STATES_START_POSITION = 2   #...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `head_size`

Occurrences: 10

Context: ...tion else config.output_hidden_size          self.head_size = hidden_size // config.num_attention_heads      ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...act_fn = act_fn if act_fn is not None else config.hidden_act         hidden_size = hidden_size if hidden_size ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `hidden_dropout`

Occurrences: 2

Context: ...)         self.output_dropout = nn.Dropout(config.hidden_dropout)   class Wav2Vec2BertConvolutionModule(nn.Module)...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `hidden_size`

Occurrences: 38

Context: ...    nn.Module.__init__(self)         dim = config.hidden_size // config.num_attention_heads         base = conf...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `hidden_states`

Occurrences: 194

Context: ...ew_attention_mask def _compute_new_attention_mask(hidden_states: torch.Tensor, seq_lens: torch.Tensor):     """  ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `https`

Occurrences: 5

Context: ...trix c and matrix d             # as described in https://huggingface.co/papers/1901.02860 Section 3.3   ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...            k = math.sqrt(module.groups / (module.in_channels * module.kernel_size[0]))                 init.un...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...:             k = math.sqrt(1 / module.projection.in_features)             init.uniform_(module.projection.weig...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)              if module.bias is not None:        ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `input_features`

Occurrences: 13

Context: ...l_prefix = "wav2vec2_bert"     main_input_name = "input_features"     input_modalities = "audio"     supports_grad...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `input_length`

Occurrences: 2

Context: ...ne else add_adapter          def _conv_out_length(input_length, kernel_size, stride, padding):             # 1D ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `input_lengths`

Occurrences: 7

Context: ...f _get_feat_extract_output_lengths(         self, input_lengths: Union[torch.LongTensor, int], add_adapter: Optio...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ..._bert"     main_input_name = "input_features"     input_modalities = "audio"     supports_gradient_checkpointing = T...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `intermediate_act_fn`

Occurrences: 1

Context: ...dden_size, config.intermediate_size)         self.intermediate_act_fn = ACT2FN[act_fn] if isinstance(act_fn, str) else ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `intermediate_dense`

Occurrences: 1

Context: ....Dropout(config.activation_dropout)          self.intermediate_dense = nn.Linear(hidden_size, config.intermediate_size...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `intermediate_dropout`

Occurrences: 1

Context: ... is not None else config.hidden_size         self.intermediate_dropout = nn.Dropout(config.activation_dropout)          ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `intermediate_ffn`

Occurrences: 4

Context: ...ig) if config.add_adapter else None          self.intermediate_ffn = None         if config.use_intermediate_ffn_bef...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...ntermediate_dense = nn.Linear(hidden_size, config.intermediate_size)         self.intermediate_act_fn = ACT2FN[act_fn...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `inv_freq`

Occurrences: 3

Context: ...     base = config.rotary_embedding_base          inv_freq = 1.0 / (base ** (torch.arange(0, dim, 2, dtype=t...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `is_adapter_attention`

Occurrences: 4

Context: ...beddings.     """      def __init__(self, config, is_adapter_attention=False):         nn.Module.__init__(self)         ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 2

Context: ...port ACT2FN from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `is_fsdp_managed_module`

Occurrences: 2

Context: ...ed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_module from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv1d):             init.kaiming_normal_(module.weight)              if module.bias is not...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `kernel_size`

Occurrences: 12

Context: ...,             2 * config.hidden_size,             kernel_size=1,             stride=1,             padding=0,  ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `key_length`

Occurrences: 2

Context: ...type == "relative_key":             query_length, key_length = query.shape[2], key.shape[2]              posit...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `labels_mask`

Occurrences: 3

Context: ...         # when not being attended to             labels_mask = labels >= 0             target_lengths = labels...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `layer_norm`

Occurrences: 4

Context: ... config):         super().__init__()         self.layer_norm = nn.LayerNorm(config.feature_projection_input_di...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `layer_norm_eps`

Occurrences: 11

Context: ...m(config.feature_projection_input_dim, eps=config.layer_norm_eps)         self.projection = nn.Linear(config.featu...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...d zero3 all gpus must run in sync                 layer_outputs = layer(                     hidden_states,      ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `layer_weights`

Occurrences: 5

Context: ...ctor),         ):             if hasattr(module, "layer_weights"):                 init.constant_(module.layer_we...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `layerdrop_prob`

Occurrences: 2

Context: ...e)          for layer in self.layers:             layerdrop_prob = torch.rand([])             sub_sampled_lengths ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `left_max_position_embeddings`

Occurrences: 5

Context: ...beddings_type == "relative_key":             self.left_max_position_embeddings = config.left_max_position_embeddings            ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `linear_k`

Occurrences: 2

Context: ... nn.Linear(hidden_size, hidden_size)         self.linear_k = nn.Linear(hidden_size, hidden_size)         sel...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `linear_out`

Occurrences: 2

Context: ... nn.Linear(hidden_size, hidden_size)         self.linear_out = nn.Linear(hidden_size, hidden_size)          se...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `linear_pos`

Occurrences: 1

Context: ...ormation for positional encoding             self.linear_pos = nn.Linear(hidden_size, hidden_size, bias=False)...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `linear_q`

Occurrences: 2

Context: ... not is_adapter_attention else None          self.linear_q = nn.Linear(hidden_size, hidden_size)         sel...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `linear_v`

Occurrences: 2

Context: ... nn.Linear(hidden_size, hidden_size)         self.linear_v = nn.Linear(hidden_size, hidden_size)         sel...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `lm_head`

Occurrences: 1

Context: ...elf.dropout(hidden_states)          logits = self.lm_head(hidden_states)          loss = None         if la...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `log_probs`

Occurrences: 2

Context: ...      # ctc_loss doesn't support fp16             log_probs = nn.functional.log_softmax(logits, dim=-1, dtype...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `log_softmax`

Occurrences: 1

Context: ...upport fp16             log_probs = nn.functional.log_softmax(logits, dim=-1, dtype=torch.float32).transpose(0,...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `loss_fct`

Occurrences: 4

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             loss = loss_fct(...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...onfig     base_model_prefix = "wav2vec2_bert"     main_input_name = "input_features"     input_modalities = "audio"...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `mask_feature_prob`

Occurrences: 1

Context: ...         if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Pa...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `mask_seq_len`

Occurrences: 4

Context: ... shape `(batch, seq_len)`     """     batch_size, mask_seq_len = hidden_states.shape[:2]      indices = torch.ar...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `mask_time_indices`

Occurrences: 4

Context: ...tion_mask: Optional[torch.Tensor] = None,         mask_time_indices: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `mask_time_prob`

Occurrences: 1

Context: ...ng vector if mask prob is > 0.0         if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:         ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `masked_fill`

Occurrences: 3

Context: ...ones((batch_size, mask_seq_len))      mask = mask.masked_fill(bool_mask, 0)      return mask   class Wav2Vec2Be...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `masked_select`

Occurrences: 1

Context: ...sk.sum(-1)             flattened_targets = labels.masked_select(labels_mask)              # ctc_loss doesn't supp...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `masked_spec_embed`

Occurrences: 3

Context: ...v2Vec2BertModel):             if hasattr(module, "masked_spec_embed"):                 init.uniform_(module.masked_sp...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `math`

Occurrences: 5

Context: ...import math from typing import Optional, Union  import torch ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `mean_features`

Occurrences: 6

Context: ...ng         if attention_mask is None:             mean_features = hidden_states.mean(dim=1)             std_featu...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...ations.fsdp import is_fsdp_managed_module from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modelin...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...k_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     CausalLMOutput,...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...Vec2BaseModelOutput,     XVectorOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...xpand(-1, mask_seq_len)      mask = hidden_states.new_ones((batch_size, mask_seq_len))      mask = mask.mask...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `non_padded_lengths`

Occurrences: 2

Context: ... able to run         # on inference mode.         non_padded_lengths = attention_mask.cumsum(dim=-1)[:, -1]          o...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `norm_hidden_states`

Occurrences: 3

Context: ...hidden states are needed for quantization         norm_hidden_states = self.layer_norm(hidden_states)         hidden_s...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `norm_weights`

Occurrences: 6

Context: ...s = torch.stack(hidden_states, dim=1)             norm_weights = nn.functional.softmax(self.layer_weights, dim=-...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `num_adapter_layers`

Occurrences: 2

Context: ...ec2BertAdapterLayer(config) for _ in range(config.num_adapter_layers))         self.layerdrop = config.layerdrop      ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...(self)         dim = config.hidden_size // config.num_attention_heads         base = config.rotary_embedding_base      ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `num_heads`

Occurrences: 7

Context: ...n_size // config.num_attention_heads         self.num_heads = config.num_attention_heads         self.positio...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...ec2BertEncoderLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `num_labels`

Occurrences: 12

Context: ...Indices should be in `[0, ...,             config.num_labels - 1]`. If `config.num_labels == 1` a regression l...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `num_positions`

Occurrences: 2

Context: ... config.right_max_position_embeddings             num_positions = self.left_max_position_embeddings + self.right_...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `output_attentions`

Occurrences: 31

Context: ...mbeddings: Optional[torch.Tensor] = None,         output_attentions: bool = False,     ) -> tuple[torch.Tensor, Optio...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `output_dense`

Occurrences: 1

Context: ...isinstance(act_fn, str) else act_fn          self.output_dense = nn.Linear(config.intermediate_size, hidden_size...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `output_dropout`

Occurrences: 1

Context: ...nfig.intermediate_size, hidden_size)         self.output_dropout = nn.Dropout(config.hidden_dropout)   class Wav2V...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `output_embeddings`

Occurrences: 4

Context: ...t([mean_features, std_features], dim=-1)          output_embeddings = self.feature_extractor(statistic_pooling)      ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `output_hidden_size`

Occurrences: 5

Context: ...dden_size if not is_adapter_attention else config.output_hidden_size          self.head_size = hidden_size // config.n...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `output_hidden_states`

Occurrences: 29

Context: ...sk=None,         output_attentions=False,         output_hidden_states=False,         return_dict=True,     ):         a...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `output_lengths`

Occurrences: 4

Context: ...s = attention_mask.cumsum(dim=-1)[:, -1]          output_lengths = self._get_feat_extract_output_lengths(non_padde...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...et_lengths,                     blank=self.config.pad_token_id,                     reduction=self.config.ctc_lo...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `padding_mask`

Occurrences: 3

Context: ...dden_states.mean(dim=1)         else:             padding_mask = self._get_feature_vector_attention_mask(hidden_...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `pooled_output`

Occurrences: 3

Context: ...s)         if attention_mask is None:             pooled_output = hidden_states.mean(dim=1)         else:        ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `pos_bias_u`

Occurrences: 3

Context: ...co/papers/1901.02860 Section 3.3             self.pos_bias_u = nn.Parameter(torch.zeros(self.num_heads, self.h...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `pos_bias_v`

Occurrences: 3

Context: ...self.num_heads, self.head_size))             self.pos_bias_v = nn.Parameter(torch.zeros(self.num_heads, self.h...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `position_embeddings_type`

Occurrences: 11

Context: ...m_heads = config.num_attention_heads         self.position_embeddings_type = config.position_embeddings_type if not is_adapt...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `position_ids_l`

Occurrences: 2

Context: ...ength = query.shape[2], key.shape[2]              position_ids_l = torch.arange(query_length, dtype=torch.long, de...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `position_ids_r`

Occurrences: 2

Context: ...ice=hidden_states.device).view(-1, 1)             position_ids_r = torch.arange(key_length, dtype=torch.long, devi...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `positional_embedding`

Occurrences: 4

Context: ... self.right_max_position_embeddings)              positional_embedding = self.distance_embedding(distance + self.left_ma...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      def freeze_feature_encoder(self):         ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `proj_codevector_dim`

Occurrences: 1

Context: ...             masked extracted features in *config.proj_codevector_dim* space.         """         output_attentions = o...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `proj_layer_norm`

Occurrences: 4

Context: ...size, config.output_hidden_size)             self.proj_layer_norm = nn.LayerNorm(config.output_hidden_size, eps=con...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `query_key_states`

Occurrences: 6

Context: ...e query/key states can be != value states         query_key_states = hidden_states         value_states = hidden_sta...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...on_embeddings_type == "relative_key":             query_length, key_length = query.shape[2], key.shape[2]       ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...loat() / dim))         # Ignore copy         self.register_buffer("inv_freq", inv_freq, persistent=False)         s...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `relative_key`

Occurrences: 2

Context: ...e))          if self.position_embeddings_type == "relative_key":             self.left_max_position_embeddings =...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `relative_position_attn_weights`

Occurrences: 2

Context: ...e=query.dtype)  # fp16 compatibility              relative_position_attn_weights = torch.einsum("bhld,lrd->bhlr", query, positiona...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `relative_position_embeddings`

Occurrences: 16

Context: ...tion_mask: Optional[torch.Tensor] = None,         relative_position_embeddings: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...elf.wav2vec2_bert.parameters():             param.requires_grad = False      def forward(         self,         i...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `residual_conv`

Occurrences: 2

Context: ...mbed_dim, eps=config.layer_norm_eps)         self.residual_conv = nn.Conv1d(             embed_dim,             2...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `residual_layer_norm`

Occurrences: 2

Context: ...e          # 1. residual convolution         self.residual_layer_norm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `return_dict`

Occurrences: 37

Context: ...alse,         output_hidden_states=False,         return_dict=True,     ):         all_hidden_states = () if ou...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `right_max_position_embeddings`

Occurrences: 4

Context: ...fig.left_max_position_embeddings             self.right_max_position_embeddings = config.right_max_position_embeddings           ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `rotary_embedding_base`

Occurrences: 1

Context: ... config.num_attention_heads         base = config.rotary_embedding_base          inv_freq = 1.0 / (base ** (torch.arange(...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...input_length + 2 * padding - kernel_size, stride, rounding_mode="floor") + 1          if add_adapter:            ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...f_attn_dropout = nn.Dropout(dropout)         self.self_attn = Wav2Vec2BertSelfAttention(config)          # Co...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `self_attn_conv`

Occurrences: 2

Context: ...mbed_dim, eps=config.layer_norm_eps)         self.self_attn_conv = nn.Conv1d(             embed_dim,             2...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `self_attn_dropout`

Occurrences: 4

Context: ...mbed_dim, eps=config.layer_norm_eps)         self.self_attn_dropout = nn.Dropout(dropout)         self.self_attn = Wa...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...rd(config)          # Self-Attention         self.self_attn_layer_norm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `seq_len`

Occurrences: 11

Context: ...  Computes an attention mask of the form `(batch, seq_len)` with an attention for each element in the batch...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `seq_lens`

Occurrences: 12

Context: ...e_new_attention_mask(hidden_states: torch.Tensor, seq_lens: torch.Tensor):     """     Computes an attention...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...   # self-attention mechanism         batch_size, sequence_length, hidden_size = hidden_states.size()          # ma...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `skip_the_layer`

Occurrences: 3

Context: ...dropout_probability = torch.rand([])              skip_the_layer = self.training and dropout_probability < self.co...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `statistic_pooling`

Occurrences: 2

Context: ... std_features = torch.stack(std_features)         statistic_pooling = torch.cat([mean_features, std_features], dim=-1...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `std_features`

Occurrences: 6

Context: ..._features = hidden_states.mean(dim=1)             std_features = hidden_states.std(dim=1)         else:         ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `sub_sampled_lengths`

Occurrences: 8

Context: ...es = self.proj_layer_norm(hidden_states)          sub_sampled_lengths = None         if attention_mask is not None:    ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...nput_features"     input_modalities = "audio"     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `synced_gpus`

Occurrences: 2

Context: ...     relative_position_embeddings = None          synced_gpus = is_deepspeed_zero3_enabled() or is_fsdp_managed...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `target_lang`

Occurrences: 2

Context: ...2ConformerForCTC):     def __init__(self, config, target_lang: Optional[str] = None):         r"""         targ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `target_length`

Occurrences: 2

Context: ...labels (`torch.LongTensor` of shape `(batch_size, target_length)`, *optional*):             Labels for connection...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `target_lengths`

Occurrences: 2

Context: ...            labels_mask = labels >= 0             target_lengths = labels_mask.sum(-1)             flattened_targe...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `tdnn_layer`

Occurrences: 2

Context: ...ates = self.projector(hidden_states)          for tdnn_layer in self.tdnn:             hidden_states = tdnn_la...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `tdnn_output_lengths`

Occurrences: 2

Context: ...ut_lengths(attention_mask.sum(dim=1))             tdnn_output_lengths = self._get_tdnn_output_lengths(feat_extract_outp...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `torch`

Occurrences: 78

Context: ...t math from typing import Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initiali...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `transformers.models.seamless_m4t_v2.modeling_seamless_m4t_v2._compute_new_attention_mask`

Occurrences: 1

Context: ..._HIDDEN_STATES_START_POSITION = 2   # Copied from transformers.models.seamless_m4t_v2.modeling_seamless_m4t_v2._compute_new_attention_mask def _compute_new_attention_mask(hidden_states: to...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `typing`

Occurrences: 1

Context: ...import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `use_intermediate_ffn_before_adapter`

Occurrences: 1

Context: ...   self.intermediate_ffn = None         if config.use_intermediate_ffn_before_adapter:             self.intermediate_ffn = Wav2Vec2Bert...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `use_return_dict`

Occurrences: 5

Context: ..._dict if return_dict is not None else self.config.use_return_dict          hidden_states, extract_features = self.f...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `use_weighted_layer_sum`

Occurrences: 6

Context: ...       output_hidden_states = True if self.config.use_weighted_layer_sum else output_hidden_states          outputs = self...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `value_states`

Occurrences: 3

Context: ...         query_key_states = hidden_states         value_states = hidden_states          if self.position_embeddi...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...s. Indices are selected in `[-100, 0, ..., config.vocab_size - 1]`.             All labels set to `-100` are i...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `xavier_uniform_`

Occurrences: 2

Context: ...sattr(module, "pos_bias_u"):                 init.xavier_uniform_(module.pos_bias_u)             if hasattr(module,...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

### `zero_infinity`

Occurrences: 1

Context: ...lf.config.ctc_loss_reduction,                     zero_infinity=self.config.ctc_zero_infinity,                 ) ...

[View in documentation](modular_wav2vec2_bert.py_docs.md)

