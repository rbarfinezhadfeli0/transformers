# Keywords: modeling_wav2vec2_bert.py

**File**: `src/transformers/models/wav2vec2_bert/modeling_wav2vec2_bert.py`
**Keywords extracted**: 302

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...integrations.deepspeed import is_deepspee...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `AMSoftmaxLoss`

Occurrences: 3

Context: ...dden_layers + 1))         elif isinstance(module, AMSoftmaxLoss):  # noqa: F821             init.normal_(module.w...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     CausalLMOutput,     SequenceClassifierOutput...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ...]:         r"""         mask_time_indices (`torch.BoolTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 4

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `FloatTensor`

Occurrences: 5

Context: ...eq_lens`.     Args:         hidden_states (`torch.FloatTensor` of shape `(batch, seq_len, *)`):             The...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ..._4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `GroupNorm`

Occurrences: 1

Context: ...        elif isinstance(module, (nn.LayerNorm, nn.GroupNorm)):             init.zeros_(module.bias)          ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `LayerDrop`

Occurrences: 1

Context: ...dden_states + (hidden_states,)              # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `LayerNorm`

Occurrences: 12

Context: ...  super().__init__()         self.layer_norm = nn.LayerNorm(config.feature_projection_input_dim, eps=config.l...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `LoRA`

Occurrences: 3

Context: ...     warnings.warn(                     "Detected LoRA on TDNNLayer. LoRA weights won't be applied due t...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `LongTensor`

Occurrences: 9

Context: ...lengths(         self, input_lengths: Union[torch.LongTensor, int], add_adapter: Optional[bool] = None     ): ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `LoraLayer`

Occurrences: 2

Context: ...lable():             from peft.tuners.lora import LoraLayer          if is_peft_available():             if i...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...t(config.hidden_dropout)         self.layers = nn.ModuleList([Wav2Vec2BertEncoderLayer(config) for _ in range(...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `Optional`

Occurrences: 45

Context: ...🚨🚨 import math import warnings from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...   XVectorOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, is_peft_avai...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...rt (     BaseModelOutput,     CausalLMOutput,     SequenceClassifierOutput,     TokenClassifierOutput,     Wav2Vec2BaseModel...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `SpecAugment`

Occurrences: 6

Context: ... mask spans for a given shape. Used to implement [SpecAugment: A Simple Data Augmentation Method for     ASR](h...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `TDNNLayer`

Occurrences: 4

Context: ...loss(logits, labels)          return loss   class TDNNLayer(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...CausalLMOutput,     SequenceClassifierOutput,     TokenClassifierOutput,     Wav2Vec2BaseModelOutput,     XVectorOutput, ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `ValueError`

Occurrences: 9

Context: ...wise_kernel_size - 1) % 2 == 1:             raise ValueError("`config.conv_depthwise_kernel_size` should be a ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertAdapter`

Occurrences: 2

Context: ...attentions=all_self_attentions,         )   class Wav2Vec2BertAdapter(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertAdapterLayer`

Occurrences: 2

Context: ...r_norm = None         self.layers = nn.ModuleList(Wav2Vec2BertAdapterLayer(config) for _ in range(config.num_adapter_layers)...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertConfig`

Occurrences: 3

Context: ...vailable from .configuration_wav2vec2_bert import Wav2Vec2BertConfig   class Wav2Vec2BertRotaryPositionalEmbedding(nn....

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertConvolutionModule`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class Wav2Vec2BertConvolutionModule(nn.Module):     """Convolution block used in the ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertEncoder`

Occurrences: 2

Context: ...        return hidden_states, attn_weigts   class Wav2Vec2BertEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertEncoderLayer`

Occurrences: 2

Context: ...rt(self.head_size)          return scores   class Wav2Vec2BertEncoderLayer(GradientCheckpointingLayer):     """Conformer blo...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertFeatureProjection`

Occurrences: 3

Context: ...      return relative_position_embeddings   class Wav2Vec2BertFeatureProjection(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertFeedForward`

Occurrences: 5

Context: ... return hidden_states, norm_hidden_states   class Wav2Vec2BertFeedForward(nn.Module):     def __init__(self, config, act_fn...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertForAudioFrameClassification`

Occurrences: 3

Context: ...          (Wav2Vec2BertForSequenceClassification, Wav2Vec2BertForAudioFrameClassification, Wav2Vec2BertForXVector),         ):             ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertForCTC`

Occurrences: 3

Context: ...st Temporal Classification (CTC).     """ ) class Wav2Vec2BertForCTC(Wav2Vec2BertPreTrainedModel):     def __init__(se...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertForSequenceClassification`

Occurrences: 3

Context: ...elif isinstance(             module,             (Wav2Vec2BertForSequenceClassification, Wav2Vec2BertForAudioFrameClassification, Wav2Vec...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertForXVector`

Occurrences: 3

Context: ...ication, Wav2Vec2BertForAudioFrameClassification, Wav2Vec2BertForXVector),         ):             if hasattr(module, "laye...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertModel`

Occurrences: 7

Context: ....bias, a=-k, b=k)         elif isinstance(module, Wav2Vec2BertModel):             if hasattr(module, "masked_spec_emb...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertPreTrainedModel`

Occurrences: 7

Context: ...     return hidden_states   @auto_docstring class Wav2Vec2BertPreTrainedModel(PreTrainedModel):     config: Wav2Vec2BertConfig ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertRelPositionalEmbedding`

Occurrences: 2

Context: ...n self.cached_rotary_positional_embedding   class Wav2Vec2BertRelPositionalEmbedding(nn.Module):     """Relative positional encoding m...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertRotaryPositionalEmbedding`

Occurrences: 2

Context: ...n_wav2vec2_bert import Wav2Vec2BertConfig   class Wav2Vec2BertRotaryPositionalEmbedding(nn.Module):     """Rotary positional embedding   ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertSelfAttention`

Occurrences: 5

Context: ...nspose(1, 2)         return hidden_states   class Wav2Vec2BertSelfAttention(nn.Module):     """Construct an Wav2Vec2BertSelfA...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `__init__`

Occurrences: 34

Context: ...huggingface.co/papers/2104.09864     """      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `_apply_relative_embeddings`

Occurrences: 2

Context: ...ce.co/papers/1901.02860             scores = self._apply_relative_embeddings(                 query=query, key=key, relative_p...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `_apply_rotary_embedding`

Occurrences: 2

Context: ...            )             query_key_states = self._apply_rotary_embedding(query_key_states, relative_position_embeddings)  ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `_compute_mask_indices`

Occurrences: 3

Context: ...([-1]).bool()         return attention_mask   def _compute_mask_indices(     shape: tuple[int, int],     mask_prob: float...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `_compute_new_attention_mask`

Occurrences: 3

Context: ...s.models.seamless_m4t_v2.modeling_seamless_m4t_v2._compute_new_attention_mask def _compute_new_attention_mask(hidden_states: to...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `_compute_sub_sample_lengths_from_attention_mask`

Occurrences: 2

Context: ...     self.stride = config.adapter_stride      def _compute_sub_sample_lengths_from_attention_mask(self, seq_lens):         if seq_lens is None:    ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `_conv_out_length`

Occurrences: 4

Context: ...add_adapter is None else add_adapter          def _conv_out_length(input_length, kernel_size, stride, padding):     ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 4

Context: ...normal_(module.weight)      # Ignore copy     def _get_feat_extract_output_lengths(         self, input_lengths: Union[torch.LongTen...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `_get_feature_vector_attention_mask`

Occurrences: 2

Context: ...         )          return input_lengths      def _get_feature_vector_attention_mask(         self, feature_vector_length: int, attent...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `_get_tdnn_output_lengths`

Occurrences: 2

Context: ...             param.requires_grad = False      def _get_tdnn_output_lengths(self, input_lengths: Union[torch.LongTensor, int]...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `_mask_hidden_states`

Occurrences: 2

Context: ...inal processing         self.post_init()      def _mask_hidden_states(         self,         hidden_states: torch.Float...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 2

Context: ...ed_module from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `act_fn`

Occurrences: 9

Context: ...orward(nn.Module):     def __init__(self, config, act_fn=None, hidden_size=None):         super().__init__...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `activation_dropout`

Occurrences: 1

Context: ...    self.intermediate_dropout = nn.Dropout(config.activation_dropout)          self.intermediate_dense = nn.Linear(hid...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `adapter_act`

Occurrences: 1

Context: ...n = Wav2Vec2BertFeedForward(config, act_fn=config.adapter_act, hidden_size=embed_dim)      def forward(        ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `adapter_kernel_size`

Occurrences: 4

Context: ...nfig.layerdrop          self.kernel_size = config.adapter_kernel_size         self.stride = config.adapter_stride      ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `adapter_stride`

Occurrences: 3

Context: ....adapter_kernel_size         self.stride = config.adapter_stride      def _compute_sub_sample_lengths_from_attenti...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `add_adapter`

Occurrences: 18

Context: ...elf, input_lengths: Union[torch.LongTensor, int], add_adapter: Optional[bool] = None     ):         """        ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...s=False,         return_dict=True,     ):         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          conv...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `apply_spec_augment`

Occurrences: 2

Context: ...apers/1904.08779).         """          # `config.apply_spec_augment` can set masking to False         if not getattr(...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...size)          self.dropout = nn.Dropout(p=config.attention_dropout)          if self.position_embeddings_type == "re...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `attention_mask`

Occurrences: 88

Context: ...nv_dropout)      def forward(self, hidden_states, attention_mask=None):         hidden_states = self.layer_norm(hi...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `attn_weights`

Occurrences: 1

Context: ...r         # encoder layer.         hidden_states, attn_weights = self.self_attn(             hidden_states,     ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `attn_weigts`

Occurrences: 2

Context: ..._layer_norm(hidden_states)         hidden_states, attn_weigts = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `auto_docstring`

Occurrences: 12

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, is_peft_available from .configuration_wav2vec2_b...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...TrainedModel):     config: Wav2Vec2BertConfig     base_model_prefix = "wav2vec2_bert"     main_input_name = "input_fe...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `batch_size`

Occurrences: 28

Context: ...or]]]:         # self-attention mechanism         batch_size, sequence_length, hidden_size = hidden_states.siz...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `bool_mask`

Occurrences: 2

Context: ...vice=seq_lens.device).expand(batch_size, -1)      bool_mask = indices >= seq_lens.unsqueeze(1).expand(-1, mas...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `broadcast_to`

Occurrences: 2

Context: ...dices to masked spans     spec_aug_mask_idxs = np.broadcast_to(         spec_aug_mask_idxs[:, :, None], (batch_s...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `cached_rotary_positional_embedding`

Occurrences: 5

Context: ...  self.cached_sequence_length = None         self.cached_rotary_positional_embedding = None      def forward(self, hidden_states):    ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `cached_sequence_length`

Occurrences: 3

Context: ...v_freq", inv_freq, persistent=False)         self.cached_sequence_length = None         self.cached_rotary_positional_embe...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `classifier_proj_size`

Occurrences: 2

Context: ....projector = nn.Linear(config.hidden_size, config.classifier_proj_size)         self.classifier = nn.Linear(config.class...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `compute_num_masked_span`

Occurrences: 3

Context: ...g     epsilon = np.random.rand(1).item()      def compute_num_masked_span(input_length):         """Given input length, com...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `conformer_conv_dropout`

Occurrences: 2

Context: ...       )         self.dropout = nn.Dropout(config.conformer_conv_dropout)      def forward(self, hidden_states, attention_...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `conv_attention_mask`

Occurrences: 5

Context: ...         output_attentions: bool = False,         conv_attention_mask: Optional[torch.Tensor] = None,     ):         # ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `conv_depthwise_kernel_size`

Occurrences: 3

Context: ...g):         super().__init__()         if (config.conv_depthwise_kernel_size - 1) % 2 == 1:             raise ValueError("`con...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `conv_module`

Occurrences: 2

Context: ...ig)          # Conformer Convolution         self.conv_module = Wav2Vec2BertConvolutionModule(config)          ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `cos_embeddings`

Occurrences: 2

Context: ...ings = torch.cat((freqs, freqs), dim=-1)          cos_embeddings = embeddings.cos()[:, None, None, :]         sin_...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `cos_theta`

Occurrences: 3

Context: ...unctional.normalize(hidden_states, dim=1)         cos_theta = torch.mm(hidden_states, weight)         psi = c...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `ctc_loss`

Occurrences: 2

Context: ... labels.masked_select(labels_mask)              # ctc_loss doesn't support fp16             log_probs = nn.f...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `ctc_loss_reduction`

Occurrences: 1

Context: ...ken_id,                     reduction=self.config.ctc_loss_reduction,                     zero_infinity=self.config.ct...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `ctc_zero_infinity`

Occurrences: 1

Context: ...on,                     zero_infinity=self.config.ctc_zero_infinity,                 )          if not return_dict:  ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ..._STATES_START_POSITION = 2   @auto_docstring(     custom_intro="""     Wav2Vec2Bert Model with a `language model...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `d_model`

Occurrences: 5

Context: ...ax_len = config.max_source_positions         self.d_model = config.hidden_size         self.pe = None      ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `depthwise_conv`

Occurrences: 3

Context: ...  )         self.glu = nn.GLU(dim=1)         self.depthwise_conv = nn.Conv1d(             config.hidden_size,     ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `depthwise_layer_norm`

Occurrences: 2

Context: ...,             bias=False,         )          self.depthwise_layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `distance_embedding`

Occurrences: 2

Context: ...ight_max_position_embeddings + 1             self.distance_embedding = nn.Embedding(num_positions, self.head_size)    ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `div_term`

Occurrences: 5

Context: ..., dtype=torch.int64).float().unsqueeze(1)         div_term = torch.exp(             torch.arange(0, self.d_m...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `dropout_probability`

Occurrences: 2

Context: ...co/papers/1909.11556 for description)             dropout_probability = torch.rand([])              skip_the_layer = se...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `dummy_mask_idx`

Occurrences: 3

Context: ...n which we can use as a dummy mask id             dummy_mask_idx = sequence_length - 1         else:             d...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `embed_dim`

Occurrences: 14

Context: ...self, config):         super().__init__()         embed_dim = config.hidden_size         dropout = config.att...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `embed_positions`

Occurrences: 5

Context: ...n_embeddings_type == "relative":             self.embed_positions = Wav2Vec2BertRelPositionalEmbedding(config)     ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ... attention_mask=attention_mask         )          encoder_outputs = self.encoder(             hidden_states,       ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `end_idx`

Occurrences: 2

Context: ....size(1) // 2 - hidden_states.size(1) + 1         end_idx = self.pe.size(1) // 2 + hidden_states.size(1)   ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `expand_padding_mask`

Occurrences: 2

Context: ...dden_states.shape[1], attention_mask)             expand_padding_mask = padding_mask.unsqueeze(-1).repeat(1, 1, hidden_...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `expanded_hidden_states`

Occurrences: 2

Context: ...0]          if self.intermediate_ffn:             expanded_hidden_states = self.intermediate_ffn(hidden_states)           ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `extend_pe`

Occurrences: 3

Context: ...g.hidden_size         self.pe = None         self.extend_pe(torch.tensor(0.0).expand(1, self.max_len))      d...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `extract_features`

Occurrences: 4

Context: ...lf.config.use_return_dict          hidden_states, extract_features = self.feature_projection(input_features)        ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `feat_extract_output_lengths`

Occurrences: 2

Context: ...idden_states.std(dim=1)         else:             feat_extract_output_lengths = self._get_feat_extract_output_lengths(attention...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `feat_proj_dropout`

Occurrences: 1

Context: ...en_size)         self.dropout = nn.Dropout(config.feat_proj_dropout)      def forward(self, hidden_states):         #...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `feature_dim`

Occurrences: 8

Context: ...head attention output.         # (batch, seq_len, feature_dim) -> (batch, feature_dim, seq_len)         residua...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `feature_extractor`

Occurrences: 2

Context: ...f.tdnn = nn.ModuleList(tdnn_layers)          self.feature_extractor = nn.Linear(config.tdnn_dim[-1] * 2, config.xvect...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...config)         self.config = config         self.feature_projection = Wav2Vec2BertFeatureProjection(config)          ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `feature_projection_input_dim`

Occurrences: 2

Context: ..._()         self.layer_norm = nn.LayerNorm(config.feature_projection_input_dim, eps=config.layer_norm_eps)         self.projecti...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `feature_vector_length`

Occurrences: 2

Context: ..._get_feature_vector_attention_mask(         self, feature_vector_length: int, attention_mask: torch.LongTensor, add_adapt...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `ffn_layer_norm`

Occurrences: 2

Context: ...out(dropout)          # Feed-forward         self.ffn_layer_norm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `final_dropout`

Occurrences: 1

Context: ...(config)         self.dropout = nn.Dropout(config.final_dropout)          self.target_lang = target_lang         ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...n2 = Wav2Vec2BertFeedForward(config)         self.final_layer_norm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `flattened_targets`

Occurrences: 2

Context: ... target_lengths = labels_mask.sum(-1)             flattened_targets = labels.masked_select(labels_mask)              ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `forward`

Occurrences: 20

Context: ...ached_rotary_positional_embedding = None      def forward(self, hidden_states):         sequence_length = h...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `freeze_base_model`

Occurrences: 3

Context: ...inal processing         self.post_init()      def freeze_base_model(self):         """         Calling this function ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...antiate the model as follows: `Wav2Vec2BertForCTC.from_pretrained(..., vocab_size=vocab_size)`. "                 "...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `head_size`

Occurrences: 16

Context: ...tion else config.output_hidden_size          self.head_size = hidden_size // config.num_attention_heads      ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...act_fn = act_fn if act_fn is not None else config.hidden_act         hidden_size = hidden_size if hidden_size ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `hidden_dropout`

Occurrences: 2

Context: ...)         self.output_dropout = nn.Dropout(config.hidden_dropout)      def forward(self, hidden_states):         h...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `hidden_size`

Occurrences: 46

Context: ...:         super().__init__()         dim = config.hidden_size // config.num_attention_heads         base = conf...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `hidden_states`

Occurrences: 254

Context: ...ositional_embedding = None      def forward(self, hidden_states):         sequence_length = hidden_states.shape[1...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `https`

Occurrences: 12

Context: ...   """Rotary positional embedding     Reference : https://blog.eleuther.ai/rotary-embeddings/ Paper: http...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...            k = math.sqrt(module.groups / (module.in_channels * module.kernel_size[0]))                 init.un...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `in_conv_dim`

Occurrences: 3

Context: ...er_id=0):         super().__init__()         self.in_conv_dim = config.tdnn_dim[layer_id - 1] if layer_id > 0 e...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...:             k = math.sqrt(1 / module.projection.in_features)             init.uniform_(module.projection.weig...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)              if module.bias is not None:        ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `input_dim`

Occurrences: 2

Context: ... AMSoftmaxLoss(nn.Module):     def __init__(self, input_dim, num_labels, scale=30.0, margin=0.4):         sup...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `input_features`

Occurrences: 13

Context: ...l_prefix = "wav2vec2_bert"     main_input_name = "input_features"     input_modalities = "audio"     supports_grad...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `input_len`

Occurrences: 1

Context: ... parts             # the length of self.pe is 2 * input_len - 1             if self.pe.size(1) >= x.size(1) *...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `input_length`

Occurrences: 13

Context: ...ne else add_adapter          def _conv_out_length(input_length, kernel_size, stride, padding):             # 1D ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `input_lengths`

Occurrences: 13

Context: ...f _get_feat_extract_output_lengths(         self, input_lengths: Union[torch.LongTensor, int], add_adapter: Optio...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ..._bert"     main_input_name = "input_features"     input_modalities = "audio"     supports_gradient_checkpointing = T...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `intermediate_act_fn`

Occurrences: 2

Context: ...dden_size, config.intermediate_size)         self.intermediate_act_fn = ACT2FN[act_fn] if isinstance(act_fn, str) else ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `intermediate_dense`

Occurrences: 2

Context: ....Dropout(config.activation_dropout)          self.intermediate_dense = nn.Linear(hidden_size, config.intermediate_size...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `intermediate_dropout`

Occurrences: 2

Context: ... is not None else config.hidden_size         self.intermediate_dropout = nn.Dropout(config.activation_dropout)          ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `intermediate_ffn`

Occurrences: 4

Context: ...ig) if config.add_adapter else None          self.intermediate_ffn = None         if config.use_intermediate_ffn_bef...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...ntermediate_dense = nn.Linear(hidden_size, config.intermediate_size)         self.intermediate_act_fn = ACT2FN[act_fn...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `inv_freq`

Occurrences: 6

Context: ...     base = config.rotary_embedding_base          inv_freq = 1.0 / (base ** (torch.arange(0, dim, 2, dtype=t...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `is_adapter_attention`

Occurrences: 4

Context: ...beddings.     """      def __init__(self, config, is_adapter_attention=False):         super().__init__()         hidden...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 2

Context: ...port ACT2FN from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `is_fsdp_managed_module`

Occurrences: 2

Context: ...ed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_module from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `is_peft_available`

Occurrences: 3

Context: ...TrainedModel from ...utils import auto_docstring, is_peft_available from .configuration_wav2vec2_bert import Wav2Vec2...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv1d):             init.kaiming_normal_(module.weight)              if module.bias is not...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `kernel_size`

Occurrences: 19

Context: ...,             2 * config.hidden_size,             kernel_size=1,             stride=1,             padding=0,  ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `key_length`

Occurrences: 2

Context: ...type == "relative_key":             query_length, key_length = query.shape[2], key.shape[2]              posit...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `labels_mask`

Occurrences: 3

Context: ...         # when not being attended to             labels_mask = labels >= 0             target_lengths = labels...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `layer_id`

Occurrences: 7

Context: ...NLayer(nn.Module):     def __init__(self, config, layer_id=0):         super().__init__()         self.in_co...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `layer_norm`

Occurrences: 4

Context: ... config):         super().__init__()         self.layer_norm = nn.LayerNorm(config.feature_projection_input_di...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `layer_norm_eps`

Occurrences: 11

Context: ...m(config.feature_projection_input_dim, eps=config.layer_norm_eps)         self.projection = nn.Linear(config.featu...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...d zero3 all gpus must run in sync                 layer_outputs = layer(                     hidden_states,      ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `layer_weights`

Occurrences: 8

Context: ...ctor),         ):             if hasattr(module, "layer_weights"):                 init.constant_(module.layer_we...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `layerdrop_prob`

Occurrences: 2

Context: ...e)          for layer in self.layers:             layerdrop_prob = torch.rand([])             sub_sampled_lengths ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `left_max_position_embeddings`

Occurrences: 5

Context: ...beddings_type == "relative_key":             self.left_max_position_embeddings = config.left_max_position_embeddings            ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `linear_k`

Occurrences: 2

Context: ... nn.Linear(hidden_size, hidden_size)         self.linear_k = nn.Linear(hidden_size, hidden_size)         sel...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `linear_out`

Occurrences: 2

Context: ... nn.Linear(hidden_size, hidden_size)         self.linear_out = nn.Linear(hidden_size, hidden_size)          se...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `linear_pos`

Occurrences: 2

Context: ...ormation for positional encoding             self.linear_pos = nn.Linear(hidden_size, hidden_size, bias=False)...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `linear_q`

Occurrences: 2

Context: ... not is_adapter_attention else None          self.linear_q = nn.Linear(hidden_size, hidden_size)         sel...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `linear_v`

Occurrences: 2

Context: ... nn.Linear(hidden_size, hidden_size)         self.linear_v = nn.Linear(hidden_size, hidden_size)         sel...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `lm_head`

Occurrences: 2

Context: ...er else config.hidden_size         )         self.lm_head = nn.Linear(output_hidden_size, config.vocab_size...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `log_probs`

Occurrences: 2

Context: ...      # ctc_loss doesn't support fp16             log_probs = nn.functional.log_softmax(logits, dim=-1, dtype...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `log_softmax`

Occurrences: 1

Context: ...upport fp16             log_probs = nn.functional.log_softmax(logits, dim=-1, dtype=torch.float32).transpose(0,...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `loss_fct`

Occurrences: 4

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             loss = loss_fct(...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...onfig     base_model_prefix = "wav2vec2_bert"     main_input_name = "input_features"     input_modalities = "audio"...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `mask_feature_indices`

Occurrences: 6

Context: ... apply SpecAugment along feature axis             mask_feature_indices = _compute_mask_indices(                 (batch_s...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `mask_feature_length`

Occurrences: 1

Context: ...ure_prob,                 mask_length=self.config.mask_feature_length,                 min_masks=self.config.mask_featu...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `mask_feature_min_masks`

Occurrences: 1

Context: ...ure_length,                 min_masks=self.config.mask_feature_min_masks,             )             mask_feature_indices =...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `mask_feature_prob`

Occurrences: 3

Context: ...         if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Pa...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `mask_length`

Occurrences: 24

Context: ...shape: tuple[int, int],     mask_prob: float,     mask_length: int,     attention_mask: Optional[torch.LongTens...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `mask_prob`

Occurrences: 7

Context: ...ute_mask_indices(     shape: tuple[int, int],     mask_prob: float,     mask_length: int,     attention_mask:...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `mask_seq_len`

Occurrences: 4

Context: ... shape `(batch, seq_len)`     """     batch_size, mask_seq_len = hidden_states.shape[:2]      indices = torch.ar...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `mask_time_indices`

Occurrences: 12

Context: ...        hidden_states: torch.FloatTensor,         mask_time_indices: Optional[torch.FloatTensor] = None,         atte...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `mask_time_length`

Occurrences: 1

Context: ...ime_prob,                 mask_length=self.config.mask_time_length,                 attention_mask=attention_mask,  ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `mask_time_min_masks`

Occurrences: 1

Context: ...ntion_mask,                 min_masks=self.config.mask_time_min_masks,             )             mask_time_indices = to...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `mask_time_prob`

Occurrences: 3

Context: ...ng vector if mask prob is > 0.0         if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:         ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `masked_fill`

Occurrences: 3

Context: ...t None:             hidden_states = hidden_states.masked_fill(~attention_mask.bool().unsqueeze(-1), 0.0)       ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `masked_select`

Occurrences: 1

Context: ...sk.sum(-1)             flattened_targets = labels.masked_select(labels_mask)              # ctc_loss doesn't supp...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `masked_spec_embed`

Occurrences: 5

Context: ...v2Vec2BertModel):             if hasattr(module, "masked_spec_embed"):                 init.uniform_(module.masked_sp...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `math`

Occurrences: 7

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 import math import warnings from typing import Optional, Unio...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `max_len`

Occurrences: 2

Context: ... config):         super().__init__()         self.max_len = config.max_source_positions         self.d_mode...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `max_num_masked_span`

Occurrences: 7

Context: ...th), dtype=bool)     spec_aug_mask_idxs = []      max_num_masked_span = compute_num_masked_span(sequence_length)      i...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `max_source_positions`

Occurrences: 1

Context: ... super().__init__()         self.max_len = config.max_source_positions         self.d_model = config.hidden_size        ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `mean_features`

Occurrences: 6

Context: ...ng         if attention_mask is None:             mean_features = hidden_states.mean(dim=1)             std_featu...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `min_masks`

Occurrences: 5

Context: ...tion_mask: Optional[torch.LongTensor] = None,     min_masks: int = 0, ) -> np.ndarray:     """     Computes r...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...ations.fsdp import is_fsdp_managed_module from ...modeling_attn_mask_utils import _prepare_4d_attention_mask from ...modelin...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...k_utils import _prepare_4d_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     CausalLMOutput,...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...Vec2BaseModelOutput,     XVectorOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...xpand(-1, mask_seq_len)      mask = hidden_states.new_ones((batch_size, mask_seq_len))      mask = mask.mask...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `non_padded_lengths`

Occurrences: 2

Context: ... able to run         # on inference mode.         non_padded_lengths = attention_mask.cumsum(dim=-1)[:, -1]          o...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `norm_hidden_states`

Occurrences: 3

Context: ...hidden states are needed for quantization         norm_hidden_states = self.layer_norm(hidden_states)         hidden_s...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `norm_weights`

Occurrences: 6

Context: ...s = torch.stack(hidden_states, dim=1)             norm_weights = nn.functional.softmax(self.layer_weights, dim=-...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `num_adapter_layers`

Occurrences: 2

Context: ...ec2BertAdapterLayer(config) for _ in range(config.num_adapter_layers))         self.layerdrop = config.layerdrop      ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `num_attention_heads`

Occurrences: 3

Context: ...it__()         dim = config.hidden_size // config.num_attention_heads         base = config.rotary_embedding_base      ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ...n_size // config.num_attention_heads         self.num_heads = config.num_attention_heads         self.positio...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `num_hidden_layers`

Occurrences: 5

Context: ...ec2BertEncoderLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `num_labels`

Occurrences: 22

Context: ...r = nn.Linear(config.classifier_proj_size, config.num_labels)          # Initialize weights and apply final pr...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `num_layers`

Occurrences: 9

Context: ...wav2vec2_bert = Wav2Vec2BertModel(config)         num_layers = config.num_hidden_layers + 1  # transformer lay...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `num_masked`

Occurrences: 1

Context: ...quence_length // mask_length          # make sure num_masked span is also <= input_length - (mask_length - 1) ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `num_masked_span`

Occurrences: 11

Context: ...ompute how many spans should be masked"""         num_masked_span = int(mask_prob * input_length / mask_length + ep...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `num_positions`

Occurrences: 2

Context: ... config.right_max_position_embeddings             num_positions = self.left_max_position_embeddings + self.right_...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...rnings from typing import Optional, Union  import numpy as np import torch from torch import nn from torc...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...eta - self.margin          onehot = nn.functional.one_hot(labels, self.num_labels)         logits = self.sc...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `out_conv_dim`

Occurrences: 3

Context: ...d > 0 else config.tdnn_dim[layer_id]         self.out_conv_dim = config.tdnn_dim[layer_id]         self.kernel_s...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `output_attentions`

Occurrences: 31

Context: ...mbeddings: Optional[torch.Tensor] = None,         output_attentions: bool = False,     ) -> tuple[torch.Tensor, Optio...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `output_dense`

Occurrences: 2

Context: ...isinstance(act_fn, str) else act_fn          self.output_dense = nn.Linear(config.intermediate_size, hidden_size...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `output_dropout`

Occurrences: 2

Context: ...nfig.intermediate_size, hidden_size)         self.output_dropout = nn.Dropout(config.hidden_dropout)      def forw...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `output_embeddings`

Occurrences: 4

Context: ...t([mean_features, std_features], dim=-1)          output_embeddings = self.feature_extractor(statistic_pooling)      ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `output_hidden_size`

Occurrences: 8

Context: ...dden_size if not is_adapter_attention else config.output_hidden_size          self.head_size = hidden_size // config.n...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `output_hidden_states`

Occurrences: 29

Context: ...sk=None,         output_attentions=False,         output_hidden_states=False,         return_dict=True,     ):         a...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `output_lengths`

Occurrences: 4

Context: ...s = attention_mask.cumsum(dim=-1)[:, -1]          output_lengths = self._get_feat_extract_output_lengths(non_padde...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...et_lengths,                     blank=self.config.pad_token_id,                     reduction=self.config.ctc_lo...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `padding_mask`

Occurrences: 3

Context: ...dden_states.mean(dim=1)         else:             padding_mask = self._get_feature_vector_attention_mask(hidden_...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `pe_negative`

Occurrences: 6

Context: ...ve = torch.zeros(x.size(1), self.d_model)         pe_negative = torch.zeros(x.size(1), self.d_model)         po...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `pe_positive`

Occurrences: 6

Context: ...ative relative positions otherwise (i<j).         pe_positive = torch.zeros(x.size(1), self.d_model)         pe...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `peft.tuners.lora`

Occurrences: 1

Context: ...         if is_peft_available():             from peft.tuners.lora import LoraLayer          if is_peft_available():...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `pooled_output`

Occurrences: 3

Context: ...s)         if attention_mask is None:             pooled_output = hidden_states.mean(dim=1)         else:        ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `pos_bias_u`

Occurrences: 4

Context: ...co/papers/1901.02860 Section 3.3             self.pos_bias_u = nn.Parameter(torch.zeros(self.num_heads, self.h...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `pos_bias_v`

Occurrences: 4

Context: ...self.num_heads, self.head_size))             self.pos_bias_v = nn.Parameter(torch.zeros(self.num_heads, self.h...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `position_embeddings_type`

Occurrences: 11

Context: ...m_heads = config.num_attention_heads         self.position_embeddings_type = config.position_embeddings_type if not is_adapt...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `position_ids_l`

Occurrences: 2

Context: ...ength = query.shape[2], key.shape[2]              position_ids_l = torch.arange(query_length, dtype=torch.long, de...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `position_ids_r`

Occurrences: 2

Context: ...ice=hidden_states.device).view(-1, 1)             position_ids_r = torch.arange(key_length, dtype=torch.long, devi...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `positional_embedding`

Occurrences: 4

Context: ... self.right_max_position_embeddings)              positional_embedding = self.distance_embedding(distance + self.left_ma...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...e weights and apply final processing         self.post_init()      def _mask_hidden_states(         self,    ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `proj_codevector_dim`

Occurrences: 1

Context: ...             masked extracted features in *config.proj_codevector_dim* space.         """         output_attentions = o...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `proj_layer_norm`

Occurrences: 4

Context: ...size, config.output_hidden_size)             self.proj_layer_norm = nn.LayerNorm(config.output_hidden_size, eps=con...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `proj_relative_position_embeddings`

Occurrences: 8

Context: ...       # => (batch, head, 2*time1-1, d_k)         proj_relative_position_embeddings = self.linear_pos(relative_position_embeddings)  ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `put_along_axis`

Occurrences: 1

Context: ..._length - 1      # scatter indices to mask     np.put_along_axis(spec_aug_mask, spec_aug_mask_idxs, 1, -1)      re...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `q_with_bias_u`

Occurrences: 2

Context: ..._k)         query = query.transpose(1, 2)         q_with_bias_u = (query + self.pos_bias_u).transpose(1, 2)      ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `q_with_bias_v`

Occurrences: 2

Context: ...(query + self.pos_bias_u).transpose(1, 2)         q_with_bias_v = (query + self.pos_bias_v).transpose(1, 2)      ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `query_key_states`

Occurrences: 6

Context: ...e query/key states can be != value states         query_key_states = hidden_states         value_states = hidden_sta...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...on_embeddings_type == "relative_key":             query_length, key_length = query.shape[2], key.shape[2]       ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...loat() / dim))         # Ignore copy         self.register_buffer("inv_freq", inv_freq, persistent=False)         s...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `relative_key`

Occurrences: 2

Context: ...e))          if self.position_embeddings_type == "relative_key":             self.left_max_position_embeddings =...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `relative_position_attn_weights`

Occurrences: 2

Context: ...e=query.dtype)  # fp16 compatibility              relative_position_attn_weights = torch.einsum("bhld,lrd->bhlr", query, positiona...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `relative_position_embeddings`

Occurrences: 24

Context: ...f.pe.size(1) // 2 + hidden_states.size(1)         relative_position_embeddings = self.pe[:, start_idx:end_idx]          return r...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `requires_grad`

Occurrences: 4

Context: ...elf.wav2vec2_bert.parameters():             param.requires_grad = False      @auto_docstring     def forward(    ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `residual_conv`

Occurrences: 2

Context: ...mbed_dim, eps=config.layer_norm_eps)         self.residual_conv = nn.Conv1d(             embed_dim,             2...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `residual_layer_norm`

Occurrences: 2

Context: ...e          # 1. residual convolution         self.residual_layer_norm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `return_dict`

Occurrences: 37

Context: ...alse,         output_hidden_states=False,         return_dict=True,     ):         all_hidden_states = () if ou...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `right_max_position_embeddings`

Occurrences: 4

Context: ...fig.left_max_position_embeddings             self.right_max_position_embeddings = config.right_max_position_embeddings           ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `rotary_embedding_base`

Occurrences: 1

Context: ... config.num_attention_heads         base = config.rotary_embedding_base          inv_freq = 1.0 / (base ** (torch.arange(...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `rotated_states`

Occurrences: 2

Context: ...hidden_states[..., self.head_size // 2 :]         rotated_states = torch.cat((-rotated_states_end, rotated_states_...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `rotated_states_begin`

Occurrences: 3

Context: ...en_states = hidden_states.transpose(0, 1)         rotated_states_begin = hidden_states[..., : self.head_size // 2]      ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `rotated_states_end`

Occurrences: 2

Context: ...hidden_states[..., : self.head_size // 2]         rotated_states_end = hidden_states[..., self.head_size // 2 :]      ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...input_length + 2 * padding - kernel_size, stride, rounding_mode="floor") + 1          if add_adapter:            ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `scores_ac`

Occurrences: 2

Context: ...         # => (batch, head, time1, time2)         scores_ac = torch.matmul(q_with_bias_u, key.transpose(-2, -...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `scores_bd`

Occurrences: 14

Context: ...     # => (batch, head, time1, 2*time1-1)         scores_bd = torch.matmul(q_with_bias_v, proj_relative_posit...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `scores_bd_padded`

Occurrences: 4

Context: ...=scores_bd.device, dtype=scores_bd.dtype)         scores_bd_padded = torch.cat([zero_pad, scores_bd], dim=-1)       ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `scores_bd_padded_shape`

Occurrences: 2

Context: ... torch.cat([zero_pad, scores_bd], dim=-1)         scores_bd_padded_shape = scores_bd.size()[:2] + (scores_bd.shape[3] + 1,...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...f_attn_dropout = nn.Dropout(dropout)         self.self_attn = Wav2Vec2BertSelfAttention(config)          # Co...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `self_attn_conv`

Occurrences: 2

Context: ...mbed_dim, eps=config.layer_norm_eps)         self.self_attn_conv = nn.Conv1d(             embed_dim,             2...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `self_attn_dropout`

Occurrences: 4

Context: ...mbed_dim, eps=config.layer_norm_eps)         self.self_attn_dropout = nn.Dropout(dropout)         self.self_attn = Wa...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...rd(config)          # Self-Attention         self.self_attn_layer_norm = nn.LayerNorm(embed_dim, eps=config.layer_norm_e...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `seq_len`

Occurrences: 11

Context: ...  Computes an attention mask of the form `(batch, seq_len)` with an attention for each element in the batch...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `seq_lens`

Occurrences: 12

Context: ...pute_sub_sample_lengths_from_attention_mask(self, seq_lens):         if seq_lens is None:             return...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `sequence_length`

Occurrences: 31

Context: ...ne      def forward(self, hidden_states):         sequence_length = hidden_states.shape[1]          if sequence_len...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `sin_embeddings`

Occurrences: 2

Context: ...ings = embeddings.cos()[:, None, None, :]         sin_embeddings = embeddings.sin()[:, None, None, :]         # Co...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `skip_the_layer`

Occurrences: 3

Context: ...dropout_probability = torch.rand([])              skip_the_layer = self.training and dropout_probability < self.co...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `spec_aug_mask`

Occurrences: 4

Context: ..._size)]     )      # SpecAugment mask to fill     spec_aug_mask = np.zeros((batch_size, sequence_length), dtype=b...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `spec_aug_mask_idx`

Occurrences: 6

Context: ...th)          # get random indices to mask         spec_aug_mask_idx = np.random.choice(             np.arange(input_l...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `spec_aug_mask_idxs`

Occurrences: 14

Context: ...os((batch_size, sequence_length), dtype=bool)     spec_aug_mask_idxs = []      max_num_masked_span = compute_num_maske...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `start_idx`

Occurrences: 2

Context: ...r):         self.extend_pe(hidden_states)         start_idx = self.pe.size(1) // 2 - hidden_states.size(1) + ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `statistic_pooling`

Occurrences: 2

Context: ... std_features = torch.stack(std_features)         statistic_pooling = torch.cat([mean_features, std_features], dim=-1...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `std_features`

Occurrences: 6

Context: ..._features = hidden_states.mean(dim=1)             std_features = hidden_states.std(dim=1)         else:         ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `sub_sampled_lengths`

Occurrences: 8

Context: ...es = self.proj_layer_norm(hidden_states)          sub_sampled_lengths = None         if attention_mask is not None:    ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...nput_features"     input_modalities = "audio"     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `synced_gpus`

Occurrences: 2

Context: ...     relative_position_embeddings = None          synced_gpus = is_deepspeed_zero3_enabled() or is_fsdp_managed...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `target_lang`

Occurrences: 4

Context: ...tPreTrainedModel):     def __init__(self, config, target_lang: Optional[str] = None):         r"""         targ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `target_length`

Occurrences: 2

Context: ...labels (`torch.LongTensor` of shape `(batch_size, target_length)`, *optional*):             Labels for connection...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `target_lengths`

Occurrences: 2

Context: ...            labels_mask = labels >= 0             target_lengths = labels_mask.sum(-1)             flattened_targe...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `tdnn_dilation`

Occurrences: 1

Context: ...n_kernel[layer_id]         self.dilation = config.tdnn_dilation[layer_id]          self.kernel = nn.Linear(self.i...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `tdnn_dim`

Occurrences: 6

Context: ...er().__init__()         self.in_conv_dim = config.tdnn_dim[layer_id - 1] if layer_id > 0 else config.tdnn_di...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `tdnn_kernel`

Occurrences: 2

Context: ...n_dim[layer_id]         self.kernel_size = config.tdnn_kernel[layer_id]         self.dilation = config.tdnn_dil...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `tdnn_layer`

Occurrences: 2

Context: ...ates = self.projector(hidden_states)          for tdnn_layer in self.tdnn:             hidden_states = tdnn_la...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `tdnn_layers`

Occurrences: 2

Context: ...(config.hidden_size, config.tdnn_dim[0])          tdnn_layers = [TDNNLayer(config, i) for i in range(len(config...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `tdnn_output_lengths`

Occurrences: 2

Context: ...ut_lengths(attention_mask.sum(dim=1))             tdnn_output_lengths = self._get_tdnn_output_lengths(feat_extract_outp...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `time_stamps`

Occurrences: 2

Context: ...ted in the dtype of the inv_freq constant         time_stamps = torch.arange(sequence_length).type_as(self.inv_...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `torch`

Occurrences: 120

Context: ...import Optional, Union  import numpy as np import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `torch.nn`

Occurrences: 4

Context: ...umpy as np import torch from torch import nn from torch.nn import CrossEntropyLoss  from ... import initiali...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `transformers.models.seamless_m4t_v2.modeling_seamless_m4t_v2._compute_new_attention_mask`

Occurrences: 1

Context: ...  )          return hidden_states   # Copied from transformers.models.seamless_m4t_v2.modeling_seamless_m4t_v2._compute_new_attention_mask def _compute_new_attention_mask(hidden_states: to...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `type_as`

Occurrences: 2

Context: ...      time_stamps = torch.arange(sequence_length).type_as(self.inv_freq)         freqs = torch.einsum("i,j-...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `typing`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 import math import warnings from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `use_intermediate_ffn_before_adapter`

Occurrences: 1

Context: ...   self.intermediate_ffn = None         if config.use_intermediate_ffn_before_adapter:             self.intermediate_ffn = Wav2Vec2Bert...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `use_return_dict`

Occurrences: 5

Context: ..._dict if return_dict is not None else self.config.use_return_dict          hidden_states, extract_features = self.f...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `use_weighted_layer_sum`

Occurrences: 9

Context: ...ormer layers + input embeddings         if config.use_weighted_layer_sum:             self.layer_weights = nn.Parameter(to...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `value_states`

Occurrences: 3

Context: ...         query_key_states = hidden_states         value_states = hidden_states          if self.position_embeddi...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `view_as`

Occurrences: 1

Context: ...e)         scores_bd = scores_bd_padded[:, :, 1:].view_as(scores_bd)         scores_bd = scores_bd[:, :, :,...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...self.target_lang = target_lang          if config.vocab_size is None:             raise ValueError(           ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 import math import warnings from typing import Optional, Union  import numpy ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `xavier_uniform_`

Occurrences: 2

Context: ...sattr(module, "pos_bias_u"):                 init.xavier_uniform_(module.pos_bias_u)             if hasattr(module,...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `xvector_output_dim`

Occurrences: 4

Context: ...actor = nn.Linear(config.tdnn_dim[-1] * 2, config.xvector_output_dim)         self.classifier = nn.Linear(config.xvect...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `zero_infinity`

Occurrences: 1

Context: ...lf.config.ctc_loss_reduction,                     zero_infinity=self.config.ctc_zero_infinity,                 ) ...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

### `zero_pad`

Occurrences: 2

Context: ...         # 5. shift matrix b and matrix d         zero_pad = torch.zeros((*scores_bd.size()[:3], 1), device=...

[View in documentation](modeling_wav2vec2_bert.py_docs.md)

