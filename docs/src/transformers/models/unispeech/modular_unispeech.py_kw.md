# Keywords: modular_unispeech.py

**File**: `src/transformers/models/unispeech/modular_unispeech.py`
**Keywords extracted**: 132

---

## Keyword Index

### `AttributeError`

Occurrences: 1

Context: ...  def freeze_feature_encoder(self):         raise AttributeError("Not needed for UniSpeech")      def forward(    ...

[View in documentation](modular_unispeech.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...import torch         >>> from transformers import AutoFeatureExtractor, UniSpeechForPreTraining          >>> feature_ext...

[View in documentation](modular_unispeech.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ...]:         r"""         mask_time_indices (`torch.BoolTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modular_unispeech.py_docs.md)

### `FloatTensor`

Occurrences: 14

Context: ...al*, returned when model is in train mode, `torch.FloatTensor` of shape `(1,)`):         Total loss as the sum ...

[View in documentation](modular_unispeech.py_docs.md)

### `GroupNorm`

Occurrences: 1

Context: ...        elif isinstance(module, (nn.LayerNorm, nn.GroupNorm)):             init.zeros_(module.bias)          ...

[View in documentation](modular_unispeech.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2021 The Fairseq Authors and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_unispeech.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...(module.bias)         elif isinstance(module, (nn.LayerNorm, nn.GroupNorm)):             init.zeros_(module.b...

[View in documentation](modular_unispeech.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...t_output_lengths(self, input_lengths: Union[torch.LongTensor, int]):         """         Computes the output l...

[View in documentation](modular_unispeech.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...alization as init from ...modeling_outputs import ModelOutput, Wav2Vec2BaseModelOutput from ...modeling_utils i...

[View in documentation](modular_unispeech.py_docs.md)

### `Optional`

Occurrences: 18

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modular_unispeech.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...Vec2BaseModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modular_unispeech.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch UniSpeech model."""  import math from dataclasses...

[View in documentation](modular_unispeech.py_docs.md)

### `UniSpeech`

Occurrences: 3

Context: ...s and # limitations under the License. """PyTorch UniSpeech model."""  import math from dataclasses import da...

[View in documentation](modular_unispeech.py_docs.md)

### `UniSpeechBaseModelOutput`

Occurrences: 3

Context: ...flip([-1]).bool()         return attention_mask   UniSpeechBaseModelOutput = Wav2Vec2BaseModelOutput   class UniSpeechModel(...

[View in documentation](modular_unispeech.py_docs.md)

### `UniSpeechConfig`

Occurrences: 4

Context: ...Embedding, ) from .configuration_unispeech import UniSpeechConfig   logger = logging.get_logger(__name__)   @datacl...

[View in documentation](modular_unispeech.py_docs.md)

### `UniSpeechEncoder`

Occurrences: 2

Context: ...tion(Wav2Vec2FeatureProjection):     pass   class UniSpeechEncoder(Wav2Vec2Encoder):     pass   class UniSpeechEncod...

[View in documentation](modular_unispeech.py_docs.md)

### `UniSpeechEncoderStableLayerNorm`

Occurrences: 2

Context: ...iSpeechEncoder(Wav2Vec2Encoder):     pass   class UniSpeechEncoderStableLayerNorm(Wav2Vec2EncoderStableLayerNorm):     pass   class...

[View in documentation](modular_unispeech.py_docs.md)

### `UniSpeechFeatureEncoder`

Occurrences: 2

Context: ...av2Vec2PositionalConvEmbedding):     pass   class UniSpeechFeatureEncoder(Wav2Vec2FeatureEncoder):     pass   class UniSpee...

[View in documentation](modular_unispeech.py_docs.md)

### `UniSpeechFeatureProjection`

Occurrences: 3

Context: ...Encoder(Wav2Vec2FeatureEncoder):     pass   class UniSpeechFeatureProjection(Wav2Vec2FeatureProjection):     pass   class UniS...

[View in documentation](modular_unispeech.py_docs.md)

### `UniSpeechForCTC`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class UniSpeechForCTC(Wav2Vec2ForCTC):     pass   class UniSpeechForSeq...

[View in documentation](modular_unispeech.py_docs.md)

### `UniSpeechForPreTraining`

Occurrences: 4

Context: ...le and ctc loss for pre-training.     """ ) class UniSpeechForPreTraining(UniSpeechPreTrainedModel):     def __init__(self,...

[View in documentation](modular_unispeech.py_docs.md)

### `UniSpeechForPreTrainingOutput`

Occurrences: 4

Context: ...string(     custom_intro="""     Output type of [`UniSpeechForPreTrainingOutput`], with potential hidden states and attentions.  ...

[View in documentation](modular_unispeech.py_docs.md)

### `UniSpeechForSequenceClassification`

Occurrences: 2

Context: ...UniSpeechForCTC(Wav2Vec2ForCTC):     pass   class UniSpeechForSequenceClassification(Wav2Vec2ForSequenceClassification):     pass   __...

[View in documentation](modular_unispeech.py_docs.md)

### `UniSpeechGumbelVectorQuantizer`

Occurrences: 3

Context: ...Wav2Vec2EncoderStableLayerNorm):     pass   class UniSpeechGumbelVectorQuantizer(Wav2Vec2GumbelVectorQuantizer):     @staticmethod...

[View in documentation](modular_unispeech.py_docs.md)

### `UniSpeechModel`

Occurrences: 3

Context: ...BaseModelOutput = Wav2Vec2BaseModelOutput   class UniSpeechModel(UniSpeechPreTrainedModel, Wav2Vec2Model):     def...

[View in documentation](modular_unispeech.py_docs.md)

### `UniSpeechPositionalConvEmbedding`

Occurrences: 2

Context: ...Optional[tuple[torch.FloatTensor]] = None   class UniSpeechPositionalConvEmbedding(Wav2Vec2PositionalConvEmbedding):     pass   clas...

[View in documentation](modular_unispeech.py_docs.md)

### `UniSpeechPreTrainedModel`

Occurrences: 5

Context: ...n codevectors, perplexity   @auto_docstring class UniSpeechPreTrainedModel(PreTrainedModel):     config: UniSpeechConfig    ...

[View in documentation](modular_unispeech.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...UniSpeechPreTrainedModel, Wav2Vec2Model):     def __init__(self, config: UniSpeechConfig):         UniSpeech...

[View in documentation](modular_unispeech.py_docs.md)

### `_compute_perplexity`

Occurrences: 3

Context: ...GumbelVectorQuantizer):     @staticmethod     def _compute_perplexity(probs):         marginal_probs = probs.mean(dim=0...

[View in documentation](modular_unispeech.py_docs.md)

### `_conv_out_length`

Occurrences: 2

Context: ...the convolutional layers         """          def _conv_out_length(input_length, kernel_size, stride):             #...

[View in documentation](modular_unispeech.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 2

Context: ...   init.uniform_(module.bias, a=-k, b=k)      def _get_feat_extract_output_lengths(self, input_lengths: Union[torch.LongTensor, int]...

[View in documentation](modular_unispeech.py_docs.md)

### `_get_feature_vector_attention_mask`

Occurrences: 2

Context: ...e, stride)          return input_lengths      def _get_feature_vector_attention_mask(self, feature_vector_length: int, attention_mask:...

[View in documentation](modular_unispeech.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...ts_flex_attn = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modular_unispeech.py_docs.md)

### `attention_mask`

Occurrences: 25

Context: ..._attention_mask(self, feature_vector_length: int, attention_mask: torch.LongTensor):         # Effectively attenti...

[View in documentation](modular_unispeech.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from ..wav2vec2.modeling_wav2vec2 import...

[View in documentation](modular_unispeech.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...PreTrainedModel):     config: UniSpeechConfig     base_model_prefix = "unispeech"     main_input_name = "input_values...

[View in documentation](modular_unispeech.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ... projected_states (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.proj_codevector_dim)`): ...

[View in documentation](modular_unispeech.py_docs.md)

### `codevector_dim`

Occurrences: 1

Context: ...config)         self.project_q = nn.Linear(config.codevector_dim, config.proj_codevector_dim)         self.project...

[View in documentation](modular_unispeech.py_docs.md)

### `codevector_idx`

Occurrences: 2

Context: ...ard codevector distribution (one hot)             codevector_idx = hidden_states.argmax(dim=-1)             codeve...

[View in documentation](modular_unispeech.py_docs.md)

### `codevector_perplexity`

Occurrences: 7

Context: ...         target vectors for contrastive loss.     codevector_perplexity (`torch.FloatTensor` of shape `(1,)`):         Th...

[View in documentation](modular_unispeech.py_docs.md)

### `codevector_probs`

Occurrences: 8

Context: ...s via gumbel in differentiateable way             codevector_probs = nn.functional.gumbel_softmax(                 h...

[View in documentation](modular_unispeech.py_docs.md)

### `codevector_soft_dist`

Occurrences: 2

Context: ...es)              # compute perplexity             codevector_soft_dist = torch.softmax(                 hidden_states.vi...

[View in documentation](modular_unispeech.py_docs.md)

### `codevectors_per_group`

Occurrences: 2

Context: ...      # use probs to retrieve codevectors         codevectors_per_group = codevector_probs.unsqueeze(-1) * self.codevecto...

[View in documentation](modular_unispeech.py_docs.md)

### `compute_contrastive_logits`

Occurrences: 1

Context: ...r._freeze_parameters()      @staticmethod     def compute_contrastive_logits(         target_features: torch.FloatTensor,     ...

[View in documentation](modular_unispeech.py_docs.md)

### `configuration_unispeech`

Occurrences: 1

Context: ...del,     Wav2Vec2PositionalConvEmbedding, ) from .configuration_unispeech import UniSpeechConfig   logger = logging.get_log...

[View in documentation](modular_unispeech.py_docs.md)

### `conv_kernel`

Occurrences: 1

Context: ...       for kernel_size, stride in zip(self.config.conv_kernel, self.config.conv_stride):             input_leng...

[View in documentation](modular_unispeech.py_docs.md)

### `conv_stride`

Occurrences: 1

Context: ...tride in zip(self.config.conv_kernel, self.config.conv_stride):             input_lengths = _conv_out_length(in...

[View in documentation](modular_unispeech.py_docs.md)

### `cosine_similarity`

Occurrences: 1

Context: ...egative_features], dim=0)          logits = torch.cosine_similarity(predicted_features.float(), target_features.float...

[View in documentation](modular_unispeech.py_docs.md)

### `ctc_proj`

Occurrences: 2

Context: ...codevector_dim, config.hidden_size)          self.ctc_proj = nn.Linear(config.hidden_size, config.num_ctc_cl...

[View in documentation](modular_unispeech.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Output type of [`UniSpeechForPreTrainingO...

[View in documentation](modular_unispeech.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...ch model."""  import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modular_unispeech.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ... """PyTorch UniSpeech model."""  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modular_unispeech.py_docs.md)

### `do_stable_layer_norm`

Occurrences: 1

Context: ...onfig.hidden_size).uniform_())          if config.do_stable_layer_norm:             self.encoder = UniSpeechEncoderStabl...

[View in documentation](modular_unispeech.py_docs.md)

### `dropout_features`

Occurrences: 2

Context: ...f.unispeech = UniSpeechModel(config)         self.dropout_features = nn.Dropout(config.feat_quantizer_dropout)      ...

[View in documentation](modular_unispeech.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ... attention_mask=attention_mask         )          encoder_outputs = self.encoder(             hidden_states,       ...

[View in documentation](modular_unispeech.py_docs.md)

### `extract_features`

Occurrences: 11

Context: ...ot None else self.config.use_return_dict          extract_features = self.feature_extractor(input_values)         ex...

[View in documentation](modular_unispeech.py_docs.md)

### `feat_quantizer_dropout`

Occurrences: 1

Context: ...        self.dropout_features = nn.Dropout(config.feat_quantizer_dropout)          self.quantizer = UniSpeechGumbelVectorQ...

[View in documentation](modular_unispeech.py_docs.md)

### `feature_extractor`

Occurrences: 4

Context: ...config)         self.config = config         self.feature_extractor = UniSpeechFeatureEncoder(config)         self.fe...

[View in documentation](modular_unispeech.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...or = UniSpeechFeatureEncoder(config)         self.feature_projection = UniSpeechFeatureProjection(config)          if ...

[View in documentation](modular_unispeech.py_docs.md)

### `feature_vector_length`

Occurrences: 2

Context: ...     def _get_feature_vector_attention_mask(self, feature_vector_length: int, attention_mask: torch.LongTensor):         ...

[View in documentation](modular_unispeech.py_docs.md)

### `final_dropout`

Occurrences: 1

Context: ...classes)         self.dropout = nn.Dropout(config.final_dropout)          # Initialize weights and apply final pr...

[View in documentation](modular_unispeech.py_docs.md)

### `forward`

Occurrences: 3

Context: ...dim=-1)).sum()         return perplexity      def forward(self, hidden_states):         batch_size, sequenc...

[View in documentation](modular_unispeech.py_docs.md)

### `freeze_feature_encoder`

Occurrences: 2

Context: ...inal processing         self.post_init()      def freeze_feature_encoder(self):         raise AttributeError("Not needed f...

[View in documentation](modular_unispeech.py_docs.md)

### `from`

Occurrences: 10

Context: ...ense. """PyTorch UniSpeech model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modular_unispeech.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...     >>> feature_extractor = AutoFeatureExtractor.from_pretrained("microsoft/unispeech-large-1500h-cv")         >>>...

[View in documentation](modular_unispeech.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ispeech import UniSpeechConfig   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modular_unispeech.py_docs.md)

### `gumbel_softmax`

Occurrences: 1

Context: ... way             codevector_probs = nn.functional.gumbel_softmax(                 hidden_states.float(), tau=self....

[View in documentation](modular_unispeech.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...den_states):         batch_size, sequence_length, hidden_size = hidden_states.shape          # project to codev...

[View in documentation](modular_unispeech.py_docs.md)

### `hidden_states`

Occurrences: 24

Context: ...erplexity: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modular_unispeech.py_docs.md)

### `https`

Occurrences: 2

Context: ...s (L_d) as stated in the [official         paper](https://huggingface.co/papers/2006.11477).     projecte...

[View in documentation](modular_unispeech.py_docs.md)

### `in_channels`

Occurrences: 2

Context: ...qrt(1 / (module.conv.kernel_size[0] * module.conv.in_channels)),             )             init.constant_(modul...

[View in documentation](modular_unispeech.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...:             k = math.sqrt(1 / module.projection.in_features)             init.uniform_(module.projection.weig...

[View in documentation](modular_unispeech.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...port torch import torch.nn as nn  from ... import initialization as init from ...modeling_outputs import ModelOutp...

[View in documentation](modular_unispeech.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)              if module.bias is not None:        ...

[View in documentation](modular_unispeech.py_docs.md)

### `input_length`

Occurrences: 2

Context: ... layers         """          def _conv_out_length(input_length, kernel_size, stride):             # 1D convoluti...

[View in documentation](modular_unispeech.py_docs.md)

### `input_lengths`

Occurrences: 4

Context: ...)      def _get_feat_extract_output_lengths(self, input_lengths: Union[torch.LongTensor, int]):         """      ...

[View in documentation](modular_unispeech.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...ispeech"     main_input_name = "input_values"     input_modalities = "audio"     supports_gradient_checkpointing = T...

[View in documentation](modular_unispeech.py_docs.md)

### `input_values`

Occurrences: 5

Context: ...model_prefix = "unispeech"     main_input_name = "input_values"     input_modalities = "audio"     supports_grad...

[View in documentation](modular_unispeech.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv1d):             init.kaiming_normal_(module.weight)              if module.bias is not...

[View in documentation](modular_unispeech.py_docs.md)

### `kernel_size`

Occurrences: 6

Context: ...               std=2 * math.sqrt(1 / (module.conv.kernel_size[0] * module.conv.in_channels)),             )    ...

[View in documentation](modular_unispeech.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...     return UniSpeechBaseModelOutput(             last_hidden_state=hidden_states,             extract_features=extra...

[View in documentation](modular_unispeech.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...echConfig     base_model_prefix = "unispeech"     main_input_name = "input_values"     input_modalities = "audio"  ...

[View in documentation](modular_unispeech.py_docs.md)

### `marginal_probs`

Occurrences: 3

Context: ...ethod     def _compute_perplexity(probs):         marginal_probs = probs.mean(dim=0)         perplexity = torch.ex...

[View in documentation](modular_unispeech.py_docs.md)

### `mask_feature_prob`

Occurrences: 1

Context: ...         if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Pa...

[View in documentation](modular_unispeech.py_docs.md)

### `mask_time_indices`

Occurrences: 4

Context: ...tion_mask: Optional[torch.Tensor] = None,         mask_time_indices: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modular_unispeech.py_docs.md)

### `mask_time_prob`

Occurrences: 1

Context: ...peechFeatureProjection(config)          if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:         ...

[View in documentation](modular_unispeech.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ...squeeze(-1)         logits = transformer_features.masked_fill(sampled_replace_matrix, 0.0) + (             quan...

[View in documentation](modular_unispeech.py_docs.md)

### `masked_spec_embed`

Occurrences: 1

Context: ... config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Parameter(torch.Tensor(config.hidden_size).u...

[View in documentation](modular_unispeech.py_docs.md)

### `math`

Occurrences: 4

Context: ...e License. """PyTorch UniSpeech model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modular_unispeech.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...n  from ... import initialization as init from ...modeling_outputs import ModelOutput, Wav2Vec2BaseModelOutput from ...

[View in documentation](modular_unispeech.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...port ModelOutput, Wav2Vec2BaseModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modular_unispeech.py_docs.md)

### `negative_features`

Occurrences: 3

Context: ...      target_features: torch.FloatTensor,         negative_features: torch.FloatTensor,         predicted_features: t...

[View in documentation](modular_unispeech.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...=-1)             codevector_probs = hidden_states.new_zeros(*hidden_states.shape).scatter_(                 -...

[View in documentation](modular_unispeech.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...= True     _supports_flex_attn = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modular_unispeech.py_docs.md)

### `non_padded_lengths`

Occurrences: 2

Context: ... able to run         # on inference mode.         non_padded_lengths = attention_mask.cumsum(dim=-1)[:, -1]         ou...

[View in documentation](modular_unispeech.py_docs.md)

### `num_ctc_classes`

Occurrences: 1

Context: ...f.ctc_proj = nn.Linear(config.hidden_size, config.num_ctc_classes)         self.dropout = nn.Dropout(config.final_d...

[View in documentation](modular_unispeech.py_docs.md)

### `num_groups`

Occurrences: 4

Context: ...n_states.view(batch_size * sequence_length * self.num_groups, -1)          if self.training:             # sam...

[View in documentation](modular_unispeech.py_docs.md)

### `num_vars`

Occurrences: 1

Context: ...tch_size * sequence_length, self.num_groups, self.num_vars, -1)         codevectors = codevectors.sum(-2).vi...

[View in documentation](modular_unispeech.py_docs.md)

### `output_attentions`

Occurrences: 10

Context: ...ices: Optional[torch.FloatTensor] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modular_unispeech.py_docs.md)

### `output_hidden_states`

Occurrences: 10

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modular_unispeech.py_docs.md)

### `output_lengths`

Occurrences: 2

Context: ...hs = attention_mask.cumsum(dim=-1)[:, -1]         output_lengths = self._get_feat_extract_output_lengths(non_padde...

[View in documentation](modular_unispeech.py_docs.md)

### `positive_feature`

Occurrences: 1

Context: ...ilarity as the distance measure between         `[positive_feature, negative_features]` and `[predicted_features]`. ...

[View in documentation](modular_unispeech.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def freeze_feature_encoder(self):         ...

[View in documentation](modular_unispeech.py_docs.md)

### `predicted_features`

Occurrences: 3

Context: ...    negative_features: torch.FloatTensor,         predicted_features: torch.FloatTensor,         temperature: int = 1,...

[View in documentation](modular_unispeech.py_docs.md)

### `prob_replace_matrix`

Occurrences: 4

Context: ...s = self.project_hid(quantized_features)          prob_replace_matrix = torch.empty(transformer_features.size(0), trans...

[View in documentation](modular_unispeech.py_docs.md)

### `proj_codevector_dim`

Occurrences: 7

Context: ...r` of shape `(batch_size, sequence_length, config.proj_codevector_dim)`):         Hidden-states of the model projected ...

[View in documentation](modular_unispeech.py_docs.md)

### `project_hid`

Occurrences: 2

Context: ...tor_dim, config.proj_codevector_dim)         self.project_hid = nn.Linear(config.proj_codevector_dim, config.hi...

[View in documentation](modular_unispeech.py_docs.md)

### `project_q`

Occurrences: 3

Context: ...iSpeechGumbelVectorQuantizer(config)         self.project_q = nn.Linear(config.codevector_dim, config.proj_co...

[View in documentation](modular_unispeech.py_docs.md)

### `projected_quantized_states`

Occurrences: 3

Context: ...he masked         projected quantized states.     projected_quantized_states (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modular_unispeech.py_docs.md)

### `projected_states`

Occurrences: 3

Context: ...r](https://huggingface.co/papers/2006.11477).     projected_states (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modular_unispeech.py_docs.md)

### `quantized_features`

Occurrences: 9

Context: ...tures = self.dropout_features(outputs[1])         quantized_features, codevector_perplexity = self.quantizer(extract_f...

[View in documentation](modular_unispeech.py_docs.md)

### `replace_prob`

Occurrences: 1

Context: ..._features.size(1)).fill_(             self.config.replace_prob         )         prob_replace_matrix = prob_repl...

[View in documentation](modular_unispeech.py_docs.md)

### `return_dict`

Occurrences: 14

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Uni...

[View in documentation](modular_unispeech.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...urn torch.div(input_length - kernel_size, stride, rounding_mode="floor") + 1          for kernel_size, stride in ...

[View in documentation](modular_unispeech.py_docs.md)

### `sampled_replace_matrix`

Occurrences: 7

Context: ...rix = prob_replace_matrix.transpose(0, 1)         sampled_replace_matrix = torch.bernoulli(prob_replace_matrix).bool().to(...

[View in documentation](modular_unispeech.py_docs.md)

### `sequence_length`

Occurrences: 10

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.proj_codevector_dim)`):         Hidden-st...

[View in documentation](modular_unispeech.py_docs.md)

### `set_gumbel_temperature`

Occurrences: 1

Context: ...inal processing         self.post_init()      def set_gumbel_temperature(self, temperature: int):         """         Set ...

[View in documentation](modular_unispeech.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."input_values"     input_modalities = "audio"     supports_gradient_checkpointing = True     _supports_flash_attn = True     _suppo...

[View in documentation](modular_unispeech.py_docs.md)

### `target_features`

Occurrences: 5

Context: ...ethod     def compute_contrastive_logits(         target_features: torch.FloatTensor,         negative_features: to...

[View in documentation](modular_unispeech.py_docs.md)

### `torch`

Occurrences: 39

Context: ...aclass from typing import Optional, Union  import torch import torch.nn as nn  from ... import initializa...

[View in documentation](modular_unispeech.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from ... import initialization as init fro...

[View in documentation](modular_unispeech.py_docs.md)

### `transformer_features`

Occurrences: 8

Context: ...       return_dict=return_dict,         )         transformer_features = outputs[0]          # quantize all (unmasked) e...

[View in documentation](modular_unispeech.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...`python         >>> import torch         >>> from transformers import AutoFeatureExtractor, UniSpeechForPreTrain...

[View in documentation](modular_unispeech.py_docs.md)

### `type_as`

Occurrences: 2

Context: ...(), tau=self.temperature, hard=True             ).type_as(hidden_states)              # compute perplexity ...

[View in documentation](modular_unispeech.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch import torch...

[View in documentation](modular_unispeech.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          extract_features = self.feature_extracto...

[View in documentation](modular_unispeech.py_docs.md)

### `weight_proj`

Occurrences: 3

Context: ...ct to codevector dim         hidden_states = self.weight_proj(hidden_states)         hidden_states = hidden_sta...

[View in documentation](modular_unispeech.py_docs.md)

