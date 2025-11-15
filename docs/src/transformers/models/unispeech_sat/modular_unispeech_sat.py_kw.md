# Keywords: modular_unispeech_sat.py

**File**: `src/transformers/models/unispeech_sat/modular_unispeech_sat.py`
**Keywords extracted**: 136

---

## Keyword Index

### `AttributeError`

Occurrences: 1

Context: ...  def freeze_feature_encoder(self):         raise AttributeError("Not needed for UniSpeechSat")      def forward( ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...import torch         >>> from transformers import AutoFeatureExtractor, UniSpeechSatForPreTraining         >>> from tran...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `BoolTensor`

Occurrences: 1

Context: ...]:         r"""         mask_time_indices (`torch.BoolTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `FloatTensor`

Occurrences: 17

Context: ...al*, returned when model is in train mode, `torch.FloatTensor` of shape `(1,)`):         Total loss as the sum ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `GroupNorm`

Occurrences: 1

Context: ...        elif isinstance(module, (nn.LayerNorm, nn.GroupNorm)):             init.zeros_(module.bias)          ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2021 The Fairseq Authors and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ...(module.bias)         elif isinstance(module, (nn.LayerNorm, nn.GroupNorm)):             init.zeros_(module.b...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `LongTensor`

Occurrences: 2

Context: ...t_output_lengths(self, input_lengths: Union[torch.LongTensor, int]):         """         Computes the output l...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...alization as init from ...modeling_outputs import ModelOutput, Wav2Vec2BaseModelOutput from ...modeling_utils i...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `Optional`

Occurrences: 19

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch import torch.nn as nn  from ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...Vec2BaseModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch UniSpeechSat model."""  import math from dataclas...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `UniSpeechSat`

Occurrences: 3

Context: ...s and # limitations under the License. """PyTorch UniSpeechSat model."""  import math from dataclasses import da...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `UniSpeechSatBaseModelOutput`

Occurrences: 3

Context: ...flip([-1]).bool()         return attention_mask   UniSpeechSatBaseModelOutput = Wav2Vec2BaseModelOutput   class UniSpeechSatMod...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `UniSpeechSatConfig`

Occurrences: 4

Context: ...dding, ) from .configuration_unispeech_sat import UniSpeechSatConfig   logger = logging.get_logger(__name__)   _HIDDEN...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `UniSpeechSatEncoder`

Occurrences: 2

Context: ...tion(Wav2Vec2FeatureProjection):     pass   class UniSpeechSatEncoder(Wav2Vec2Encoder):     pass   class UniSpeechSatEn...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `UniSpeechSatEncoderStableLayerNorm`

Occurrences: 2

Context: ...eechSatEncoder(Wav2Vec2Encoder):     pass   class UniSpeechSatEncoderStableLayerNorm(Wav2Vec2EncoderStableLayerNorm):     pass   class...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `UniSpeechSatFeatureEncoder`

Occurrences: 2

Context: ...av2Vec2PositionalConvEmbedding):     pass   class UniSpeechSatFeatureEncoder(Wav2Vec2FeatureEncoder):     pass   class UniSpee...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `UniSpeechSatFeatureProjection`

Occurrences: 3

Context: ...Encoder(Wav2Vec2FeatureEncoder):     pass   class UniSpeechSatFeatureProjection(Wav2Vec2FeatureProjection):     pass   class UniS...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `UniSpeechSatForAudioFrameClassification`

Occurrences: 2

Context: ...2Vec2ForSequenceClassification):     pass   class UniSpeechSatForAudioFrameClassification(Wav2Vec2ForAudioFrameClassification):     pass   ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `UniSpeechSatForCTC`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class UniSpeechSatForCTC(Wav2Vec2ForCTC):     pass   class UniSpeechSatFor...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `UniSpeechSatForPreTraining`

Occurrences: 4

Context: ...le and ctc loss for pre-training.     """ ) class UniSpeechSatForPreTraining(UniSpeechSatPreTrainedModel):     def __init__(se...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `UniSpeechSatForPreTrainingOutput`

Occurrences: 4

Context: ...string(     custom_intro="""     Output type of [`UniSpeechSatForPreTrainingOutput`], with potential hidden states and attentions.  ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `UniSpeechSatForSequenceClassification`

Occurrences: 2

Context: ...SpeechSatForCTC(Wav2Vec2ForCTC):     pass   class UniSpeechSatForSequenceClassification(Wav2Vec2ForSequenceClassification):     pass   cl...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `UniSpeechSatForXVector`

Occurrences: 2

Context: ...ec2ForAudioFrameClassification):     pass   class UniSpeechSatForXVector(Wav2Vec2ForXVector):     pass   __all__ = [     "...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `UniSpeechSatGumbelVectorQuantizer`

Occurrences: 3

Context: ...Wav2Vec2EncoderStableLayerNorm):     pass   class UniSpeechSatGumbelVectorQuantizer(Wav2Vec2GumbelVectorQuantizer):     def __init__(...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `UniSpeechSatModel`

Occurrences: 3

Context: ...BaseModelOutput = Wav2Vec2BaseModelOutput   class UniSpeechSatModel(UniSpeechSatPreTrainedModel, Wav2Vec2Model):     ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `UniSpeechSatPositionalConvEmbedding`

Occurrences: 2

Context: ...Optional[tuple[torch.FloatTensor]] = None   class UniSpeechSatPositionalConvEmbedding(Wav2Vec2PositionalConvEmbedding):     pass   clas...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `UniSpeechSatPreTrainedModel`

Occurrences: 5

Context: ...n codevectors, perplexity   @auto_docstring class UniSpeechSatPreTrainedModel(PreTrainedModel):     config: UniSpeechSatConfig ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...Quantizer(Wav2Vec2GumbelVectorQuantizer):     def __init__(self, config):         super().__init__(config)  ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `_compute_mask_indices`

Occurrences: 1

Context: ...odels.unispeech_sat.modeling_unispeech_sat import _compute_mask_indices          >>> feature_extractor = AutoFeatureExtra...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `_compute_perplexity`

Occurrences: 3

Context: ...roups * self.num_vars)      @staticmethod     def _compute_perplexity(probs, mask=None):         marginal_probs = probs...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `_conv_out_length`

Occurrences: 2

Context: ...the convolutional layers         """          def _conv_out_length(input_length, kernel_size, stride):             #...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 2

Context: ...   init.uniform_(module.bias, a=-k, b=k)      def _get_feat_extract_output_lengths(self, input_lengths: Union[torch.LongTensor, int]...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `_get_feature_vector_attention_mask`

Occurrences: 2

Context: ...e, stride)          return input_lengths      def _get_feature_vector_attention_mask(self, feature_vector_length: int, attention_mask:...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...ts_flex_attn = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `attention_mask`

Occurrences: 25

Context: ..._attention_mask(self, feature_vector_length: int, attention_mask: torch.LongTensor):         # Effectively attenti...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from ..wav2vec2.modeling_wav2vec2 import...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...TrainedModel):     config: UniSpeechSatConfig     base_model_prefix = "unispeech_sat"     main_input_name = "input_va...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `batch_size`

Occurrences: 13

Context: ...1477).     logits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.proj_codevector_dim)`, *...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `codevector_dim`

Occurrences: 3

Context: ...config)         self.project_q = nn.Linear(config.codevector_dim, config.proj_codevector_dim)         self.project...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `codevector_idx`

Occurrences: 2

Context: ...ard codevector distribution (one hot)             codevector_idx = hidden_states.argmax(dim=-1)             codeve...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `codevector_perplexity`

Occurrences: 7

Context: ...         target vectors for contrastive loss.     codevector_perplexity (`torch.FloatTensor` of shape `(1,)`):         Th...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `codevector_probs`

Occurrences: 8

Context: ...s via gumbel in differentiateable way             codevector_probs = nn.functional.gumbel_softmax(                 h...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `codevector_soft_dist`

Occurrences: 2

Context: ...es)              # compute perplexity             codevector_soft_dist = torch.softmax(                 hidden_states.vi...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `codevectors_per_group`

Occurrences: 2

Context: ...      # use probs to retrieve codevectors         codevectors_per_group = codevector_probs.unsqueeze(-1) * self.codevecto...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `compute_contrastive_logits`

Occurrences: 1

Context: ...r._freeze_parameters()      @staticmethod     def compute_contrastive_logits(         target_features: torch.FloatTensor,     ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `configuration_unispeech_sat`

Occurrences: 1

Context: ...del,     Wav2Vec2PositionalConvEmbedding, ) from .configuration_unispeech_sat import UniSpeechSatConfig   logger = logging.get_...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `conv_kernel`

Occurrences: 1

Context: ...       for kernel_size, stride in zip(self.config.conv_kernel, self.config.conv_stride):             input_leng...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `conv_stride`

Occurrences: 1

Context: ...tride in zip(self.config.conv_kernel, self.config.conv_stride):             input_lengths = _conv_out_length(in...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `cosine_similarity`

Occurrences: 1

Context: ...egative_features], dim=0)          logits = torch.cosine_similarity(predicted_features.float(), target_features.float...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...RT_POSITION = 2   @dataclass @auto_docstring(     custom_intro="""     Output type of [`UniSpeechSatForPreTraini...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...at model."""  import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ..."PyTorch UniSpeechSat model."""  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `do_stable_layer_norm`

Occurrences: 2

Context: ...onfig.hidden_size).uniform_())          if config.do_stable_layer_norm:             self.encoder = UniSpeechSatEncoderSt...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `dropout_features`

Occurrences: 2

Context: ...eech_sat = UniSpeechSatModel(config)         self.dropout_features = nn.Dropout(config.feat_quantizer_dropout)      ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ... attention_mask=attention_mask         )          encoder_outputs = self.encoder(             hidden_states,       ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `extract_features`

Occurrences: 11

Context: ...ot None else self.config.use_return_dict          extract_features = self.feature_extractor(input_values)         ex...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `feat_quantizer_dropout`

Occurrences: 1

Context: ...        self.dropout_features = nn.Dropout(config.feat_quantizer_dropout)          self.quantizer = UniSpeechSatGumbelVect...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `feature_extractor`

Occurrences: 4

Context: ...config)         self.config = config         self.feature_extractor = UniSpeechSatFeatureEncoder(config)         self...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...= UniSpeechSatFeatureEncoder(config)         self.feature_projection = UniSpeechSatFeatureProjection(config)          ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `feature_vector_length`

Occurrences: 2

Context: ...     def _get_feature_vector_attention_mask(self, feature_vector_length: int, attention_mask: torch.LongTensor):         ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `final_dropout`

Occurrences: 1

Context: ...or_dim)          self.dropout = nn.Dropout(config.final_dropout)          self.speaker_proj = nn.Linear(config.hi...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `forward`

Occurrences: 3

Context: ...dim=-1)).sum()         return perplexity      def forward(self, hidden_states):         batch_size, sequenc...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `freeze_feature_encoder`

Occurrences: 2

Context: ...inal processing         self.post_init()      def freeze_feature_encoder(self):         raise AttributeError("Not needed f...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `from`

Occurrences: 11

Context: ...e. """PyTorch UniSpeechSat model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...     >>> feature_extractor = AutoFeatureExtractor.from_pretrained("microsoft/unispeech-sat-base")         >>> model...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._sat import UniSpeechSatConfig   logger = logging.get_logger(__name__)   _HIDDEN_STATES_START_POSITION = 2   @...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `gumbel_softmax`

Occurrences: 1

Context: ... way             codevector_probs = nn.functional.gumbel_softmax(                 hidden_states.float(), tau=self....

[View in documentation](modular_unispeech_sat.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...nfig)         self.weight_proj = nn.Linear(config.hidden_size, self.num_groups * self.num_vars)      @staticmet...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `hidden_states`

Occurrences: 24

Context: ...erplexity: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `https`

Occurrences: 2

Context: ...s (L_d) as stated in the [official         paper](https://huggingface.co/papers/2006.11477).     logits (...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `in_channels`

Occurrences: 2

Context: ...qrt(1 / (module.conv.kernel_size[0] * module.conv.in_channels)),             )             init.constant_(modul...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...:             k = math.sqrt(1 / module.projection.in_features)             init.uniform_(module.projection.weig...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...port torch import torch.nn as nn  from ... import initialization as init from ...modeling_outputs import ModelOutp...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)              if module.bias is not None:        ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `input_length`

Occurrences: 2

Context: ... layers         """          def _conv_out_length(input_length, kernel_size, stride):             # 1D convoluti...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `input_lengths`

Occurrences: 4

Context: ...)      def _get_feat_extract_output_lengths(self, input_lengths: Union[torch.LongTensor, int]):         """      ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...ech_sat"     main_input_name = "input_values"     input_modalities = "audio"     supports_gradient_checkpointing = T...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `input_values`

Occurrences: 5

Context: ...l_prefix = "unispeech_sat"     main_input_name = "input_values"     input_modalities = "audio"     supports_grad...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv1d):             init.kaiming_normal_(module.weight)              if module.bias is not...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `kernel_size`

Occurrences: 6

Context: ...               std=2 * math.sqrt(1 / (module.conv.kernel_size[0] * module.conv.in_channels)),             )    ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `label_embeddings_concat`

Occurrences: 2

Context: ....hidden_size, config.codevector_dim)         self.label_embeddings_concat = nn.Parameter(torch.FloatTensor(config.num_clust...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...  return UniSpeechSatBaseModelOutput(             last_hidden_state=hidden_states,             extract_features=extra...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...act = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         if self.config.do_stable_layer_norm:    ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `layer_norm_for_extract`

Occurrences: 2

Context: ...abel_embeddings_concat.data.zero_()          self.layer_norm_for_extract = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...onfig     base_model_prefix = "unispeech_sat"     main_input_name = "input_values"     input_modalities = "audio"  ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `marginal_probs`

Occurrences: 3

Context: ...ef _compute_perplexity(probs, mask=None):         marginal_probs = probs.mean(dim=0)         perplexity = torch.ex...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `mask_time_indices`

Occurrences: 4

Context: ...tion_mask: Optional[torch.Tensor] = None,         mask_time_indices: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `masked_spec_embed`

Occurrences: 1

Context: ...iSpeechSatFeatureProjection(config)          self.masked_spec_embed = nn.Parameter(torch.Tensor(config.hidden_size).u...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `math`

Occurrences: 4

Context: ...icense. """PyTorch UniSpeechSat model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...n  from ... import initialization as init from ...modeling_outputs import ModelOutput, Wav2Vec2BaseModelOutput from ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `modeling_unispeech_sat`

Occurrences: 1

Context: ...       >>> from transformers.models.unispeech_sat.modeling_unispeech_sat import _compute_mask_indices          >>> feature...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...port ModelOutput, Wav2Vec2BaseModelOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `negative_features`

Occurrences: 3

Context: ...      target_features: torch.FloatTensor,         negative_features: torch.FloatTensor,         predicted_features: t...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...=-1)             codevector_probs = hidden_states.new_zeros(*hidden_states.shape).scatter_(                 -...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...= True     _supports_flex_attn = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `non_padded_lengths`

Occurrences: 2

Context: ... able to run         # on inference mode.         non_padded_lengths = attention_mask.cumsum(dim=-1)[:, -1]         ou...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `num_clusters`

Occurrences: 1

Context: ...gs_concat = nn.Parameter(torch.FloatTensor(config.num_clusters, config.codevector_dim))         self.label_embed...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `num_groups`

Occurrences: 5

Context: ....weight_proj = nn.Linear(config.hidden_size, self.num_groups * self.num_vars)      @staticmethod     def _comp...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `num_vars`

Occurrences: 2

Context: ...Linear(config.hidden_size, self.num_groups * self.num_vars)      @staticmethod     def _compute_perplexity(p...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `output_attentions`

Occurrences: 10

Context: ...ices: Optional[torch.FloatTensor] = None,         output_attentions: Optional[bool] = None,         output_hidden_sta...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `output_hidden_states`

Occurrences: 10

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `output_lengths`

Occurrences: 2

Context: ...hs = attention_mask.cumsum(dim=-1)[:, -1]         output_lengths = self._get_feat_extract_output_lengths(non_padde...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `positive_feature`

Occurrences: 1

Context: ...ilarity as the distance measure between         `[positive_feature, negative_features]` and `[predicted_features]`. ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def freeze_feature_encoder(self):         ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `predicted_features`

Occurrences: 3

Context: ...    negative_features: torch.FloatTensor,         predicted_features: torch.FloatTensor,         temperature: int = 1,...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `proj_codevector_dim`

Occurrences: 8

Context: ...r` of shape `(batch_size, sequence_length, config.proj_codevector_dim)`, *optional*):         Prediction scores of the ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `project_hid`

Occurrences: 1

Context: ...tor_dim, config.proj_codevector_dim)         self.project_hid = nn.Linear(config.hidden_size, config.proj_codev...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `project_q`

Occurrences: 1

Context: ...eechSatGumbelVectorQuantizer(config)         self.project_q = nn.Linear(config.codevector_dim, config.proj_co...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `projected_quantized_states`

Occurrences: 3

Context: ...he masked         projected quantized states.     projected_quantized_states (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `projected_states`

Occurrences: 3

Context: ...output of the model before the final softmax.     projected_states (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `quantized_features`

Occurrences: 4

Context: ...         logits = extract_features         loss = quantized_features = codevector_perplexity = None          if not re...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...yer_norm:             self.layer_norm_for_extract.requires_grad = False          # Initialize weights and apply f...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `return_dict`

Occurrences: 14

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Uni...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...urn torch.div(input_length - kernel_size, stride, rounding_mode="floor") + 1          for kernel_size, stride in ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `sequence_length`

Occurrences: 11

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.proj_codevector_dim)`, *optional*):      ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `set_gumbel_temperature`

Occurrences: 1

Context: ...inal processing         self.post_init()      def set_gumbel_temperature(self, temperature: int):         """         Set ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `speaker_proj`

Occurrences: 1

Context: ... = nn.Dropout(config.final_dropout)          self.speaker_proj = nn.Linear(config.hidden_size, config.codevector...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."input_values"     input_modalities = "audio"     supports_gradient_checkpointing = True     _supports_flash_attn = True     _suppo...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `target_features`

Occurrences: 5

Context: ...ethod     def compute_contrastive_logits(         target_features: torch.FloatTensor,         negative_features: to...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `torch`

Occurrences: 40

Context: ...aclass from typing import Optional, Union  import torch import torch.nn as nn  from ... import initializa...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...yping import Optional, Union  import torch import torch.nn as nn  from ... import initialization as init fro...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `transformer_features`

Occurrences: 4

Context: ...       return_dict=return_dict,         )         transformer_features = outputs[0]          # quantize all (unmasked) e...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...`python         >>> import torch         >>> from transformers import AutoFeatureExtractor, UniSpeechSatForPreTr...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `transformers.models.unispeech_sat.modeling_unispeech_sat`

Occurrences: 1

Context: ...ctor, UniSpeechSatForPreTraining         >>> from transformers.models.unispeech_sat.modeling_unispeech_sat import _compute_mask_indices          >>> feature...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `type_as`

Occurrences: 2

Context: ...(), tau=self.temperature, hard=True             ).type_as(hidden_states)              # compute perplexity ...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch import torch...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `unispeech_sat`

Occurrences: 5

Context: ...nfig: UniSpeechSatConfig     base_model_prefix = "unispeech_sat"     main_input_name = "input_values"     input_m...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          extract_features = self.feature_extracto...

[View in documentation](modular_unispeech_sat.py_docs.md)

### `weight_proj`

Occurrences: 4

Context: ...g):         super().__init__(config)         self.weight_proj = nn.Linear(config.hidden_size, self.num_groups *...

[View in documentation](modular_unispeech_sat.py_docs.md)

