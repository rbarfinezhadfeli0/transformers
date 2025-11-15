# Keywords: modeling_seamless_m4t_v2.py

**File**: `src/transformers/models/seamless_m4t_v2/modeling_seamless_m4t_v2.py`
**Keywords extracted**: 549

---

## Keyword Index

### `ACT2FN`

Occurrences: 6

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...abulary.          Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `BartAttention`

Occurrences: 1

Context: ...opied from transformers.models.bart.modeling_bart.BartAttention.__init__ with Bart->SeamlessM4Tv2     def __init_...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `BaseModelOutput`

Occurrences: 22

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,     Seq2SeqLMOutput,     Seq2SeqModelOutput,    ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `Cache`

Occurrences: 10

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 7

Context: ...from torch import Tensor, nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `DeepSpeed`

Occurrences: 2

Context: ...th                 `FullyShardedDataParallel` and DeepSpeed ZeRO Stage 3).             kwargs (`dict[str, Any...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `DenseActDense`

Occurrences: 1

Context: ....NllbMoeDenseActDense with NllbMoe->SeamlessM4Tv2,DenseActDense->FeedForwardNetwork, d_model->hidden_size class S...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `FeedForwardNetwork`

Occurrences: 1

Context: ...tDense with NllbMoe->SeamlessM4Tv2,DenseActDense->FeedForwardNetwork, d_model->hidden_size class SeamlessM4Tv2FeedForw...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `FloatTensor`

Occurrences: 70

Context: ...MON_CUSTOM_ARGS = r"""     input_features (`torch.FloatTensor` of shape `(batch_size, sequence_length, num_bank...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `FullyShardedDataParallel`

Occurrences: 2

Context: ...needed to avoid deadlocking with                 `FullyShardedDataParallel` and DeepSpeed ZeRO Stage 3).             kwargs ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `GenerateBeamEncoderDecoderOutput`

Occurrences: 2

Context: ...rDecoderOutput`],                 - [`~generation.GenerateBeamEncoderDecoderOutput`]         """         # prepare text_decoder_inpu...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `GenerateEncoderDecoderOutput`

Occurrences: 2

Context: ...tput`] types are:                 - [`~generation.GenerateEncoderDecoderOutput`],                 - [`~generation.GenerateBeamEn...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `GenerationConfig`

Occurrences: 4

Context: ...tion.             generation_config (`~generation.GenerationConfig`, *optional*):                 The generation con...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `GenerationMixin`

Occurrences: 10

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...integrations.deepspeed import is_deepspee...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 5

Context: ...sal_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `HiFi`

Occurrences: 1

Context: ...   @auto_docstring(     custom_intro="""     Code HiFi-GAN vocoder as described in this [repository](htt...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `HifiGanResidualBlock`

Occurrences: 3

Context: ...om transformers.models.speecht5.modeling_speecht5.HifiGanResidualBlock class HifiGanResidualBlock(nn.Module):     def __...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `IntTensor`

Occurrences: 2

Context: ...dicted by the model.     waveform_lengths (`torch.IntTensor` of shape `(batch_size,)`, *optional*):         T...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `LayerDrop`

Occurrences: 4

Context: ...dden_states + (hidden_states,)              # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `LayerNorm`

Occurrences: 25

Context: ...  super().__init__()         self.layer_norm = nn.LayerNorm(config.feature_projection_input_dim, eps=config.l...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `LogitsProcessorList`

Occurrences: 2

Context: ...terize generation.             logits_processor (`LogitsProcessorList`, *optional*):                 Custom logits proc...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `LongTensor`

Occurrences: 53

Context: ...ll__`] for details.     decoder_input_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`,...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `MBart`

Occurrences: 1

Context: ...r_outputs.attentions,         )   # inspired from MBart and NllbMoe @auto_docstring(     custom_intro="""...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `ModelOutput`

Occurrences: 14

Context: ...utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from .configuration_seam...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `ModuleList`

Occurrences: 9

Context: ....speech_encoder_dropout)         self.layers = nn.ModuleList(             [SeamlessM4Tv2ConformerEncoderLayer(...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `NllbMoe`

Occurrences: 2

Context: ...b_moe.modeling_nllb_moe.NllbMoeDenseActDense with NllbMoe->SeamlessM4Tv2,DenseActDense->FeedForwardNetwork,...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `NllbMoeDenseActDense`

Occurrences: 1

Context: ...om transformers.models.nllb_moe.modeling_nllb_moe.NllbMoeDenseActDense with NllbMoe->SeamlessM4Tv2,DenseActDense->FeedFo...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `Optional`

Occurrences: 181

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import Tensor, nn...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...2BaseModelOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 10

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and         [`PreTrainedTokenizer.__call...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch SeamlessM4Tv2 model."""  import copy import math ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `RobertaEmbeddings`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_ids     def create...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2Attention`

Occurrences: 5

Context: ... incremental_indices.long() + padding_idx   class SeamlessM4Tv2Attention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2CodeHifiGan`

Occurrences: 4

Context: ...bookresearch/speech-resynthesis).     """ ) class SeamlessM4Tv2CodeHifiGan(PreTrainedModel):     config: SeamlessM4Tv2Config...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2Config`

Occurrences: 18

Context: ...ogging from .configuration_seamless_m4t_v2 import SeamlessM4Tv2Config   logger = logging.get_logger(__name__)  SEAMLESS...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2ConformerAdapter`

Occurrences: 2

Context: ...rmerAdapter with SeamlessM4T->SeamlessM4Tv2 class SeamlessM4Tv2ConformerAdapter(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2ConformerAdapterLayer`

Occurrences: 2

Context: ...dapterLayer with SeamlessM4T->SeamlessM4Tv2 class SeamlessM4Tv2ConformerAdapterLayer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2ConformerConvolutionModule`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class SeamlessM4Tv2ConformerConvolutionModule(nn.Module):     """Convolution block used in the ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2ConformerEncoder`

Occurrences: 2

Context: ...       return hidden_states, attn_weights   class SeamlessM4Tv2ConformerEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2ConformerEncoderLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class SeamlessM4Tv2ConformerEncoderLayer(GradientCheckpointingLayer):     """Conformer blo...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2ConformerFeatureProjection`

Occurrences: 3

Context: ...ECH ENCODER related code ################   class SeamlessM4Tv2ConformerFeatureProjection(nn.Module):     # Copied from transformers.models...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2ConformerFeedForward`

Occurrences: 5

Context: ...FeedForward with SeamlessM4T->SeamlessM4Tv2 class SeamlessM4Tv2ConformerFeedForward(nn.Module):     def __init__(self, config, act_fn...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2ConformerSelfAttention`

Occurrences: 5

Context: ...nspose(1, 2)         return hidden_states   class SeamlessM4Tv2ConformerSelfAttention(nn.Module):     """Construct a SeamlessM4Tv2Confo...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2Decoder`

Occurrences: 6

Context: ...sM4TDecoder with SeamlessM4T->SeamlessM4Tv2 class SeamlessM4Tv2Decoder(SeamlessM4Tv2PreTrainedModel):     def __init__( ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2DecoderLayer`

Occurrences: 5

Context: ...ecoderLayer with SeamlessM4T->SeamlessM4Tv2 class SeamlessM4Tv2DecoderLayer(GradientCheckpointingLayer):     def __init__(   ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2Encoder`

Occurrences: 6

Context: ...sM4TEncoder with SeamlessM4T->SeamlessM4Tv2 class SeamlessM4Tv2Encoder(SeamlessM4Tv2PreTrainedModel):     def __init__( ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2EncoderLayer`

Occurrences: 4

Context: ...ncoderLayer with SeamlessM4T->SeamlessM4Tv2 class SeamlessM4Tv2EncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2FeedForwardNetwork`

Occurrences: 3

Context: ...e->FeedForwardNetwork, d_model->hidden_size class SeamlessM4Tv2FeedForwardNetwork(nn.Module):     def __init__(self, config: Seamle...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2ForSpeechToSpeech`

Occurrences: 3

Context: ...ToText`],     [`SeamlessM4Tv2ForTextToSpeech`], [`SeamlessM4Tv2ForSpeechToSpeech`] and [`SeamlessM4Tv2ForTextToSpeech`].     """ )...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2ForSpeechToText`

Occurrences: 5

Context: ...ormer which can be used for S2TT.     """ ) class SeamlessM4Tv2ForSpeechToText(SeamlessM4Tv2PreTrainedModel, GenerationMixin):  ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2ForTextToSpeech`

Occurrences: 4

Context: ...Tv2Model`], [`SeamlessM4Tv2ForTextToText`],     [`SeamlessM4Tv2ForTextToSpeech`], [`SeamlessM4Tv2ForSpeechToSpeech`] and [`Seaml...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2ForTextToText`

Occurrences: 6

Context: ... generated outputs from [`SeamlessM4Tv2Model`], [`SeamlessM4Tv2ForTextToText`],     [`SeamlessM4Tv2ForTextToSpeech`], [`Seamle...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2GenerationOutput`

Occurrences: 13

Context: ...ationOutput with SeamlessM4T->SeamlessM4Tv2 class SeamlessM4Tv2GenerationOutput(ModelOutput):     r"""     waveform (`torch.Float...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2HifiGan`

Occurrences: 2

Context: ...sM4THifiGan with SeamlessM4T->SeamlessM4Tv2 class SeamlessM4Tv2HifiGan(nn.Module):     def __init__(self, config: Seamle...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2Model`

Occurrences: 3

Context: ..."     Class defining the generated outputs from [`SeamlessM4Tv2Model`], [`SeamlessM4Tv2ForTextToText`],     [`Seamless...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2PreTrainedModel`

Occurrences: 13

Context: ...ted code ################   @auto_docstring class SeamlessM4Tv2PreTrainedModel(PreTrainedModel):     config: SeamlessM4Tv2Config...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2ScaledWordEmbedding`

Occurrences: 4

Context: ...ledWordEmbedding with M2M100->SeamlessM4Tv2 class SeamlessM4Tv2ScaledWordEmbedding(nn.Embedding):     """     This module overrides ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2SinusoidalPositionalEmbedding`

Occurrences: 5

Context: ...itionalEmbedding with M2M100->SeamlessM4Tv2 class SeamlessM4Tv2SinusoidalPositionalEmbedding(nn.Module):     """This module produces sinusoida...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2SpeechEncoder`

Occurrences: 5

Context: ...eechEncoder with SeamlessM4T->SeamlessM4Tv2 class SeamlessM4Tv2SpeechEncoder(SeamlessM4Tv2PreTrainedModel):     main_input_nam...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2TextToUnitDecoder`

Occurrences: 5

Context: ...m_intro="""     Class defining the outputs from [`SeamlessM4Tv2TextToUnitDecoder`].     """ ) class SeamlessM4Tv2TextToUnitDecoder...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2TextToUnitDecoderLayer`

Occurrences: 3

Context: ...es, self_attn_weights, cross_attn_weights   class SeamlessM4Tv2TextToUnitDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2TextToUnitDecoderOutput`

Occurrences: 3

Context: ...SeamlessM4Tv2TextToUnitDecoder`].     """ ) class SeamlessM4Tv2TextToUnitDecoderOutput(ModelOutput):     r"""     padding_mask (`torch.T...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2TextToUnitForConditionalGeneration`

Occurrences: 7

Context: ...m_intro="""     Class defining the outputs from [`SeamlessM4Tv2TextToUnitForConditionalGeneration`] and         [`SeamlessM4Tv2TextToUnitModel`].  ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2TextToUnitModel`

Occurrences: 4

Context: ...extToUnitForConditionalGeneration`] and         [`SeamlessM4Tv2TextToUnitModel`].     """ ) class SeamlessM4Tv2TextToUnitOutput(...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2TextToUnitOutput`

Occurrences: 3

Context: ...[`SeamlessM4Tv2TextToUnitModel`].     """ ) class SeamlessM4Tv2TextToUnitOutput(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `SeamlessM4Tv2VariancePredictor`

Occurrences: 3

Context: ...(torch.ones(1))         self.duration_predictor = SeamlessM4Tv2VariancePredictor(             config.variance_predictor_embed_dim,...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `StoppingCriteriaList`

Occurrences: 2

Context: ...r advanced users.             stopping_criteria (`StoppingCriteriaList`, *optional*):                 Custom stopping cr...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `Tensor`

Occurrences: 91

Context: ...t Optional, Union  import torch from torch import Tensor, nn from torch.nn import CrossEntropyLoss  from ....

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `TextToUnitDecoder`

Occurrences: 1

Context: ..._init__ with SeamlessM4T->SeamlessM4Tv2, Decoder->TextToUnitDecoder     def __init__(         self,         config: S...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `ValueError`

Occurrences: 27

Context: ...en_id      if pad_token_id is None:         raise ValueError("self.model.config.pad_token_id has to be defined...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `__init__`

Occurrences: 69

Context: ...eamless_m4t.SeamlessM4TConformerFeatureProjection.__init__     def __init__(self, config):         super()._...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `_apply_chunk_attention`

Occurrences: 2

Context: ...     self.gradient_checkpointing = False      def _apply_chunk_attention(self, attention_mask, hidden_states):         """...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `_compute_new_attention_mask`

Occurrences: 12

Context: ...pad_token_id)      return shifted_input_ids   def _compute_new_attention_mask(hidden_states: torch.Tensor, seq_lens: torch.Tens...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `_compute_sub_sample_lengths_from_attention_mask`

Occurrences: 9

Context: ...(config, act_fn="relu", dropout=dropout)      def _compute_sub_sample_lengths_from_attention_mask(self, attention_mask):         pad = self.kernel_...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `_conv_out_length`

Occurrences: 5

Context: ...gan convolutional layers         """          def _conv_out_length(input_length, kernel_size, stride, pad, dilation=...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `_count_character_length_in_subword`

Occurrences: 4

Context: ...(subwords)         return subwords_batch      def _count_character_length_in_subword(         self,         input_ids,         subword...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `_get_char_input_ids`

Occurrences: 4

Context: ...ar_len          return char_count_per_id      def _get_char_input_ids(self, input_ids, subwords_batch, char_count_per_i...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `_get_dur_output_lengths`

Occurrences: 3

Context: ..._m4t.modeling_seamless_m4t.SeamlessM4TCodeHifiGan._get_dur_output_lengths     def _get_dur_output_lengths(self, input_ids, ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `_get_output_hifigan_lengths`

Occurrences: 3

Context: ..._m4t.modeling_seamless_m4t.SeamlessM4TCodeHifiGan._get_output_hifigan_lengths     def _get_output_hifigan_lengths(self, input_l...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `_hard_upsample`

Occurrences: 3

Context: ...+= char_seq_len         return char_seqs      def _hard_upsample(self, hidden_states, durations):         """     ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `_indices_to_subwords`

Occurrences: 4

Context: ...de) + 1          return seq_lens.floor()      def _indices_to_subwords(self, input_ids):         """         Returns the...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...ecoderLayer",     ]      @torch.no_grad()     def _init_weights(self, module: nn.Module):         """Initialize t...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 5

Context: ...ed_module from ...modeling_attn_mask_utils import _prepare_4d_attention_mask, _prepare_4d_causal_attention_mask from ...modeli...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `_transpose_conv_out_length`

Occurrences: 2

Context: ...ding_mode="floor") + 1             )          def _transpose_conv_out_length(input_length, kernel_size, stride, pad, dilation=...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `act_fn`

Occurrences: 9

Context: ...orward(nn.Module):     def __init__(self, config, act_fn=None, dropout=None):         super().__init__()  ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `activation_dropout`

Occurrences: 3

Context: ...en_size)         self.dropout = nn.Dropout(config.activation_dropout)         self.act = ACT2FN[config.activation_func...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `activation_fn`

Occurrences: 3

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `activation_function`

Occurrences: 6

Context: ...ivation_dropout)         self.act = ACT2FN[config.activation_function]      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `adaptor_dropout`

Occurrences: 1

Context: ...dim = config.hidden_size         dropout = config.adaptor_dropout          self.kernel_size = config.adaptor_kernel...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `adaptor_kernel_size`

Occurrences: 2

Context: ...daptor_dropout          self.kernel_size = config.adaptor_kernel_size         self.stride = config.adaptor_stride      ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `adaptor_stride`

Occurrences: 2

Context: ....adaptor_kernel_size         self.stride = config.adaptor_stride          # 1. residual convolution         self.r...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `add_adapter`

Occurrences: 1

Context: ...= SeamlessM4Tv2ConformerAdapter(config) if config.add_adapter else None         self.inner_layer_norm = nn.Laye...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `all_hidden_states`

Occurrences: 17

Context: ...s=False,         return_dict=True,     ):         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          conv...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `all_self_attns`

Occurrences: 8

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `apply_weight_norm`

Occurrences: 4

Context: ...(kernel_size * dilation - dilation) // 2      def apply_weight_norm(self):         weight_norm = nn.utils.weight_norm...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `arguments`

Occurrences: 26

Context: ...s:         kwargs (`dict`)`:              Keyword arguments are of two types:                  - Without a pr...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `attention_dropout`

Occurrences: 5

Context: ...coderLayer.__init__ with Wav2Vec2->SeamlessM4Tv2, attention_dropout->speech_encoder_dropout, torch.nn->nn     def __i...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `attention_mask`

Occurrences: 160

Context: ...er_dropout)      def forward(self, hidden_states, attention_mask=None):         hidden_states = self.layer_norm(hi...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `attention_scores`

Occurrences: 5

Context: ...uery_states = query_states * self.scaling         attention_scores = torch.matmul(query_states, key_states.transpose...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `attn_dropout`

Occurrences: 5

Context: ...=config.attention_dropout,         )         self.attn_dropout = nn.Dropout(config.dropout)         self.self_at...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `attn_output`

Occurrences: 11

Context: ...)          # => (batch, head, time1, d_k)         attn_output = torch.matmul(attn_weights, value)          # =>...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `attn_probs`

Occurrences: 1

Context: ...elf.training)          #  attn_output = torch.bmm(attn_probs, value_states) ?         context_states = torch.m...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `attn_weights`

Occurrences: 22

Context: ...2)         value = value.transpose(1, 2)          attn_weights = torch.matmul(query, key.transpose(-2, -1)) / ma...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `auto_docstring`

Occurrences: 24

Context: ...PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from .configuration_seamless_m4t_v2 impo...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...rainedModel):     config: SeamlessM4Tv2Config     base_model_prefix = "seamless_m4t_v2"     supports_gradient_checkpo...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `batch_first`

Occurrences: 2

Context: ...states = nn.utils.rnn.pad_sequence(hidden_states, batch_first=True)          return hidden_states   @auto_docst...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `batch_id`

Occurrences: 18

Context: ...ds.shape          subwords_batch = []         for batch_id in range(batch_size):             subwords = []  ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `batch_size`

Occurrences: 93

Context: ...   input_features (`torch.FloatTensor` of shape `(batch_size, sequence_length, num_banks)`):         Input aud...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `bool_mask`

Occurrences: 2

Context: ...vice=seq_lens.device).expand(batch_size, -1)      bool_mask = indices >= seq_lens.unsqueeze(1).expand(-1, mas...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ..."         # update config - used principality for bos_token_id etc.         config = copy.deepcopy(config)      ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `cache`

Occurrences: 2

Context: ...can subsequently re-use all key/value_states from cache                     curr_past_key_values = past_k...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `cache_position`

Occurrences: 16

Context: ...         output_attentions: bool = False,         cache_position: Optional[torch.Tensor] = None,     ) -> tuple[to...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `char_count_per_id`

Occurrences: 20

Context: ...         batch_size, _ = input_ids.shape          char_count_per_id = input_ids.new_zeros(input_ids.size())          ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `char_hidden_states`

Occurrences: 9

Context: ... according to characters sequence lengths         char_hidden_states = self._hard_upsample(encoder_hidden_states, char...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `char_ids`

Occurrences: 4

Context: ... subword_idx == unk_token_id:                     char_ids = [unk_token_id]                 else:           ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `char_input_ids`

Occurrences: 14

Context: ...st_init()      def forward(         self,         char_input_ids: Optional[torch.LongTensor] = None,         char_...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `char_len`

Occurrences: 10

Context: ...idx == unk_token_id:                     # We set char_len to 1 for an unk token.                     char_l...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `char_padding_mask`

Occurrences: 3

Context: ...create padding mask for character lengths         char_padding_mask = _compute_new_attention_mask(char_input_ids, cha...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `char_positions`

Occurrences: 2

Context: ...nt_per_id)         # embed char positions         char_positions = self.pos_emb_alpha_char * self.embed_char_posit...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `char_seq_len`

Occurrences: 3

Context: ...oken_id) for ch in list(subword)]                 char_seq_len = len(char_ids)                 char_seqs[batch_i...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `char_seqs`

Occurrences: 4

Context: ...t(char_count_per_id.sum(1).max().item())          char_seqs = input_ids.new_zeros((batch_size, max_len)).fill...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `char_sequence_length`

Occurrences: 3

Context: ...    `torch.Tensor`: Tensor of shape `(batch_size, char_sequence_length)` containing the id of each character.         ""...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `char_to_id`

Occurrences: 5

Context: ..."         if not hasattr(self.generation_config, "char_to_id"):             raise ValueError(                 ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `char_vocab_size`

Occurrences: 1

Context: ...x)          self.embed_char = nn.Embedding(config.char_vocab_size, config.hidden_size)         self.embed_char_posi...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `chunk_indices`

Occurrences: 6

Context: ...   sequence_len = hidden_states.shape[1]          chunk_indices = torch.arange(sequence_len, device=hidden_states...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `chunk_mask`

Occurrences: 5

Context: ...e).unsqueeze(0).expand(sequence_len, -1)          chunk_mask = (indices < start_indices) | (indices >= end_ind...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `context_states`

Occurrences: 4

Context: ...t = torch.bmm(attn_probs, value_states) ?         context_states = torch.matmul(attn_weights, value_states)       ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `conv_attention_mask`

Occurrences: 5

Context: ...         output_attentions: bool = False,         conv_attention_mask: Optional[torch.Tensor] = None,     ):         # ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `conv_depthwise_kernel_size`

Occurrences: 3

Context: ...g):         super().__init__()         if (config.conv_depthwise_kernel_size - 1) % 2 == 1:             raise ValueError("`con...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `conv_dropout`

Occurrences: 2

Context: ...m = nn.LayerNorm(config.hidden_size)         self.conv_dropout = nn.Dropout(self.dropout)      def forward(     ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `conv_layer_norm`

Occurrences: 2

Context: ...l_size=7, stride=1, padding="same")          self.conv_layer_norm = nn.LayerNorm(config.hidden_size)         self.c...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `conv_module`

Occurrences: 2

Context: ...ig)          # Conformer Convolution         self.conv_module = SeamlessM4Tv2ConformerConvolutionModule(config)...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `conv_post`

Occurrences: 5

Context: ...dilation, config.leaky_relu_slope))          self.conv_post = nn.Conv1d(channels, 1, kernel_size=7, stride=1,...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `conv_pre`

Occurrences: 5

Context: ...samples = len(config.upsample_rates)         self.conv_pre = nn.Conv1d(             model_in_dim,           ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 3

Context: ...ns remain padded.             position_ids = self.create_position_ids_from_input_ids(                 input_ids, self.padding_idx, pas...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 2

Context: ...mbeds.size()[:-1]             position_ids = self.create_position_ids_from_inputs_embeds(                 inputs_embeds, past_key_values_l...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `cross_attention`

Occurrences: 2

Context: ..._norm = nn.LayerNorm(self.embed_dim)         self.cross_attention = SeamlessM4Tv2Attention(             self.embed_...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `cross_attention_layer_norm`

Occurrences: 2

Context: ...      layer_idx=layer_idx,         )         self.cross_attention_layer_norm = nn.LayerNorm(self.embed_dim)          self.ffn ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `cross_attentions`

Occurrences: 12

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_states = curr_past_key_values.lay...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ...n_states          # Cross-Attention Block         cross_attn_weights = None         if encoder_hidden_states is not No...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `cumulative_dur_out`

Occurrences: 2

Context: ...p(unit_lengths, 0, dur_out.shape[1] - 1)          cumulative_dur_out = torch.cumsum(dur_out, dim=1)         unit_lengt...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...l key/value_states from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `current_modality`

Occurrences: 10

Context: ...M4T->SeamlessM4Tv2     def __init__(self, config, current_modality="text"):         r"""         current_modality (`...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = encoder_hidden_states if is_cross_attention els...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `custom_args`

Occurrences: 5

Context: ...         self.shared = value      @auto_docstring(custom_args=SEAMLESS_M4T_V2_COMMON_CUSTOM_ARGS)     def forwa...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `custom_intro`

Occurrences: 15

Context: ...kup matrix. """   @dataclass @auto_docstring(     custom_intro="""     Class defining the generated outputs from...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...>SeamlessM4Tv2,DenseActDense->FeedForwardNetwork, d_model->hidden_size class SeamlessM4Tv2FeedForwardNetwor...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...  import copy import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...lessM4Tv2 model."""  import copy import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `dec_attn`

Occurrences: 6

Context: ...er outputs consists of (dec_features, dec_hidden, dec_attn, padding_mask)         decoder_outputs = self.dec...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `dec_features`

Occurrences: 6

Context: ...        )          # decoder outputs consists of (dec_features, dec_hidden, dec_attn, padding_mask)         deco...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `dec_hidden`

Occurrences: 6

Context: ...     # decoder outputs consists of (dec_features, dec_hidden, dec_attn, padding_mask)         decoder_outputs ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `decoder_attention_heads`

Occurrences: 17

Context: ...onfig: SeamlessM4Tv2Config, decoder_ffn_dim=None, decoder_attention_heads=None, layer_idx=None     ):         super().__ini...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `decoder_attention_mask`

Occurrences: 11

Context: ...r denoising pre-training following the paper.     decoder_attention_mask (`torch.LongTensor` of shape `(batch_size, target...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `decoder_attentions`

Occurrences: 9

Context: ...es: Optional[tuple[torch.FloatTensor]] = None     decoder_attentions: Optional[tuple[torch.FloatTensor]] = None     en...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 15

Context: ...nit__(         self, config: SeamlessM4Tv2Config, decoder_ffn_dim=None, decoder_attention_heads=None, layer_idx=Non...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `decoder_hidden_states`

Occurrences: 9

Context: ...  padding_mask: Optional[torch.Tensor] = None     decoder_hidden_states: Optional[tuple[torch.FloatTensor]] = None     de...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `decoder_input_ids`

Occurrences: 47

Context: ...ssM4TFeatureExtractor.__call__`] for details.     decoder_input_ids (`torch.LongTensor` of shape `(batch_size, target...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 17

Context: ...or("You cannot specify both decoder_input_ids and decoder_inputs_embeds at the same time")         elif input_ids is not ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `decoder_layer`

Occurrences: 4

Context: ...n_states is not None) else None          for idx, decoder_layer in enumerate(self.layers):             # add Laye...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `decoder_layerdrop`

Occurrences: 2

Context: ... = config.dropout         self.layerdrop = config.decoder_layerdrop         self.padding_idx = config.pad_token_id   ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `decoder_layers`

Occurrences: 4

Context: ..."""     Transformer decoder consisting of *config.decoder_layers* layers. Each layer is a [`SeamlessM4Tv2DecoderLa...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `decoder_outputs`

Occurrences: 41

Context: ...ures, dec_hidden, dec_attn, padding_mask)         decoder_outputs = self.decoder(             char_input_ids=char_i...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `decoder_start_token_id`

Occurrences: 7

Context: ...right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     Shift input ids one token to t...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `depthwise_conv`

Occurrences: 3

Context: ...  )         self.glu = nn.GLU(dim=1)         self.depthwise_conv = nn.Conv1d(             config.hidden_size,     ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `depthwise_layer_norm`

Occurrences: 2

Context: ...e,             bias=False,         )         self.depthwise_layer_norm = nn.LayerNorm(config.hidden_size)         self.a...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `distance_embedding`

Occurrences: 2

Context: ...ight_max_position_embeddings + 1             self.distance_embedding = nn.Embedding(num_positions, self.head_size)    ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `do_sample`

Occurrences: 5

Context: ... generate(), e.g. `.generate(inputs, num_beams=4, do_sample=True)`.          For an overview of generation st...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `dropout_module`

Occurrences: 3

Context: ... self.ln1 = nn.LayerNorm(hidden_dim)         self.dropout_module = nn.Dropout(p=var_pred_dropout)         self.con...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `dropout_probability`

Occurrences: 8

Context: ...co/papers/1909.11556 for description)             dropout_probability = torch.rand([])              skip_the_layer = se...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `dur_out`

Occurrences: 12

Context: ...n_states, padding_mask=char_padding_mask)         dur_out = torch.clamp(torch.round(torch.expm1(log_dur_pre...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `dur_predictor`

Occurrences: 2

Context: ...ed_dropout = config.var_pred_dropout         self.dur_predictor = SeamlessM4Tv2VariancePredictor(embed_dim, embed...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `duration_predictor`

Occurrences: 2

Context: ..._alpha = nn.Parameter(torch.ones(1))         self.duration_predictor = SeamlessM4Tv2VariancePredictor(             con...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `emb_weights`

Occurrences: 4

Context: ... int, padding_idx: Optional[int] = None):         emb_weights = self.get_embedding(num_embeddings, embedding_di...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `embed_char`

Occurrences: 2

Context: ...nfig.hidden_size, self.padding_idx)          self.embed_char = nn.Embedding(config.char_vocab_size, config.hid...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `embed_char_positions`

Occurrences: 2

Context: ...char_vocab_size, config.hidden_size)         self.embed_char_positions = SeamlessM4Tv2SinusoidalPositionalEmbedding(    ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `embed_dim`

Occurrences: 60

Context: ...self, config):         super().__init__()         embed_dim = config.hidden_size         dropout = config.spe...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `embed_pos`

Occurrences: 2

Context: ...          if not self.is_t2u_encoder:             embed_pos = self.embed_positions(input)              hidden...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `embed_positions`

Occurrences: 6

Context: ...ns.weight = embed_tokens.weight              self.embed_positions = SeamlessM4Tv2SinusoidalPositionalEmbedding(    ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `embed_scale`

Occurrences: 14

Context: ...dings: int, embedding_dim: int, padding_idx: int, embed_scale: Optional[float] = 1.0):         super().__init__...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `embed_tokens`

Occurrences: 52

Context: ...elf,         config: SeamlessM4Tv2Config,         embed_tokens: Optional[nn.Embedding] = None,         is_t2u_en...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `embed_tokens_decoder`

Occurrences: 6

Context: ...elf,         config: SeamlessM4Tv2Config,         embed_tokens_decoder: Optional[nn.Embedding] = None,     ):         r"...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `embedding_dim`

Occurrences: 14

Context: ... """      def __init__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed_scale: Optional[flo...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `encoder`

Occurrences: 22

Context: ...n is identical to a vanilla Transformer         # encoder layer.         hidden_states, attn_weights = self...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `encoder_attention_heads`

Occurrences: 8

Context: ...onfig: SeamlessM4Tv2Config, encoder_ffn_dim=None, encoder_attention_heads=None):         super().__init__()         encoder...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `encoder_attention_mask`

Occurrences: 30

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `encoder_attentions`

Occurrences: 9

Context: ...es: Optional[tuple[torch.FloatTensor]] = None     encoder_attentions: Optional[tuple[torch.FloatTensor]] = None     lo...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 8

Context: ...  def __init__(self, config: SeamlessM4Tv2Config, encoder_ffn_dim=None, encoder_attention_heads=None):         supe...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `encoder_hidden_states`

Occurrences: 53

Context: ...den_state: Optional[torch.FloatTensor] = None     encoder_hidden_states: Optional[tuple[torch.FloatTensor]] = None     en...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 9

Context: ...ns: Optional[tuple[torch.FloatTensor]] = None     encoder_last_hidden_state: Optional[torch.FloatTensor] = None     encoder_h...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ... if output_attentions else None          for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.encoder_layerdrop         self.padding_idx = config.pad_token_id   ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* self attention layers. Each layer is a [`Seamles...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `encoder_outputs`

Occurrences: 117

Context: ... self.feature_projection(input_features)          encoder_outputs = self.encoder(             hidden_states,       ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...unt_per_id (`torch.Tensor` of shape `(batch_size, encoder_sequence_length)`):                 Number of characters per text...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ...ask(attention_mask, inputs_embeds.dtype)          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `end_indices`

Occurrences: 4

Context: ...es.unsqueeze(1).expand(-1, sequence_len)          end_indices = ((chunk_indices + 1) * self.config.speech_encod...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...ossary#decoder-input-ids)          Bart uses the `eos_token_id` as the starting token for `decoder_input_ids` ge...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `expanded_hidden_states`

Occurrences: 2

Context: ...      hidden_states = encoder_outputs[0]          expanded_hidden_states = self.intermediate_ffn(hidden_states)         hi...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `fairseq`

Occurrences: 1

Context: ...ymbols         are ignored. This is modified from fairseq's `utils.make_positions`.          Args:         ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `feature_dim`

Occurrences: 8

Context: ...head attention output.         # (batch, seq_len, feature_dim) -> (batch, feature_dim, seq_len)         residua...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...):         super().__init__(config)          self.feature_projection = SeamlessM4Tv2ConformerFeatureProjection(config)...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `feature_projection_input_dim`

Occurrences: 2

Context: ..._()         self.layer_norm = nn.LayerNorm(config.feature_projection_input_dim, eps=config.layer_norm_eps)         self.projecti...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `ffn_dim`

Occurrences: 5

Context: ...  def __init__(self, config: SeamlessM4Tv2Config, ffn_dim: int):         super().__init__()         self.fc...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `ffn_dropout`

Occurrences: 4

Context: ...m = nn.LayerNorm(config.hidden_size)         self.ffn_dropout = nn.Dropout(config.activation_dropout)      def ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `ffn_layer_norm`

Occurrences: 6

Context: ...out(dropout)          # Feed-forward         self.ffn_layer_norm = nn.LayerNorm(embed_dim)         self.ffn = Seam...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...essM4Tv2ConformerFeedForward(config)         self.final_layer_norm = nn.LayerNorm(embed_dim)      def forward(      ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `format_speech_generation_kwargs`

Occurrences: 5

Context: ...formers.models.seamless_m4t.modeling_seamless_m4t.format_speech_generation_kwargs with SeamlessM4T->SeamlessM4Tv2 def format_speech...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `forward`

Occurrences: 51

Context: ...n.Dropout(config.speech_encoder_dropout)      def forward(self, hidden_states):         # non-projected hid...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `from`

Occurrences: 96

Context: ... SeamlessM4Tv2 model."""  import copy import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `full_like`

Occurrences: 1

Context: ...chunk_size).long()          start_indices = torch.full_like(chunk_indices, 0)         if self.config.speech_e...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `generate`

Occurrences: 54

Context: ..._length)`, *optional*):         Default behavior: generate a tensor that ignores pad tokens in `decoder_inpu...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `generate_config`

Occurrences: 2

Context: ...nal*):                 Ad hoc parametrization of `generate_config` and/or additional model-specific kwargs that wil...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `generate_speech`

Occurrences: 9

Context: ...e,         speaker_id: Optional[int] = 0,         generate_speech: Optional[bool] = True,         **kwargs,     ) -...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `generation_config`

Occurrences: 44

Context: ...  kwargs_speech[key] = value         elif key == "generation_config":             kwargs_text[key] = value         el...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `generation_strategies`

Occurrences: 5

Context: ...amples, check out the [following         guide](./generation_strategies).          </Tip>          Parameters:           ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `get_decoder`

Occurrences: 9

Context: ...m4t.SeamlessM4TTextToUnitForConditionalGeneration.get_decoder     def get_decoder(self):         return self.mo...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `get_default_dtype`

Occurrences: 1

Context: ...[padding_idx, :] = 0          return emb.to(torch.get_default_dtype())      @torch.no_grad()     def forward(        ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `get_embedding`

Occurrences: 2

Context: ...Optional[int] = None):         emb_weights = self.get_embedding(num_embeddings, embedding_dim, padding_idx)      ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `get_encoder`

Occurrences: 11

Context: ...m4t.SeamlessM4TTextToUnitForConditionalGeneration.get_encoder     def get_encoder(self):         return self.mo...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `get_input_embeddings`

Occurrences: 11

Context: ...m4t.SeamlessM4TTextToUnitForConditionalGeneration.get_input_embeddings     def get_input_embeddings(self):         retur...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._v2 import SeamlessM4Tv2Config   logger = logging.get_logger(__name__)  SEAMLESS_M4T_V2_COMMON_CUSTOM_ARGS = r...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `get_padding`

Occurrences: 3

Context: ...ion=dilation[i],                     padding=self.get_padding(kernel_size, dilation[i]),                 )     ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         a...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 5

Context: ...en_size, eps=config.layer_norm_eps)          self.gradient_checkpointing = False      def _apply_chunk_attention(self, att...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `half_dim`

Occurrences: 3

Context: ... "Attention Is All You Need".         """         half_dim = embedding_dim // 2         emb = math.log(10000...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `head_dim`

Occurrences: 7

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         self.config = co...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `head_size`

Occurrences: 8

Context: ...s=True):         super().__init__()          self.head_size = config.hidden_size // config.speech_encoder_att...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `hidden_dim`

Occurrences: 7

Context: ...tor(nn.Module):     def __init__(self, embed_dim, hidden_dim, kernel_size, var_pred_dropout):         super()....

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `hidden_size`

Occurrences: 65

Context: ...oatTensor` of shape`(batch_size, sequence_length, hidden_size)`, *optional*):         Optionally, instead of pa...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `hidden_state`

Occurrences: 4

Context: ...tates = [                 torch.repeat_interleave(hidden_state, duration, dim=0)                 for (hidden_sta...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `hidden_states`

Occurrences: 395

Context: ...den_state: Optional[torch.FloatTensor] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     at...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `hifi_gan`

Occurrences: 10

Context: ...r_num_langs, config.lang_embed_dim)          self.hifi_gan = SeamlessM4Tv2HifiGan(config)          # Initial...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `https`

Occurrences: 11

Context: ...odify to your needs. See diagram 1 in [the paper](https://huggingface.co/papers/1910.13461) for more     ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `id_to_text`

Occurrences: 3

Context: ..."         if not hasattr(self.generation_config, "id_to_text"):             raise ValueError(                 ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...            k = math.sqrt(module.groups / (module.in_channels * module.kernel_size[0]))                 init.un...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...:             k = math.sqrt(1 / module.projection.in_features)             init.uniform_(module.projection.weig...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `incremental_indices`

Occurrences: 2

Context: ...   mask = input_ids.ne(padding_idx).int()         incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `index_select`

Occurrences: 1

Context: ...m, self.padding_idx)          return self.weights.index_select(0, position_ids.view(-1)).view(bsz, seq_len, self...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...itialize the weights"""         std = self.config.initializer_range         if isinstance(module, nn.Linear):        ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `inner_layer_norm`

Occurrences: 2

Context: ...fig) if config.add_adapter else None         self.inner_layer_norm = nn.LayerNorm(config.hidden_size)          # Ini...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `input_embeds`

Occurrences: 4

Context: ...ze=7, stride=1, padding=3)      def forward(self, input_embeds: torch.FloatTensor) -> torch.FloatTensor:        ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `input_features`

Occurrences: 58

Context: ..._)  SEAMLESS_M4T_V2_COMMON_CUSTOM_ARGS = r"""     input_features (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `input_ids`

Occurrences: 128

Context: ...he model will create this tensor by shifting the `input_ids` to the right         for denoising pre-training ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `input_length`

Occurrences: 4

Context: ... layers         """          def _conv_out_length(input_length, kernel_size, stride, pad, dilation=1):          ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `input_lengths`

Occurrences: 12

Context: ...lengths     def _get_output_hifigan_lengths(self, input_lengths: Union[torch.LongTensor, int]):         """      ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `input_modalities`

Occurrences: 5

Context: ...odel):     main_input_name = "input_features"     input_modalities = "audio"      def __init__(self, config: Seamles...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `input_shape`

Occurrences: 10

Context: ...        Returns: torch.Tensor         """         input_shape = inputs_embeds.size()[:-1]         sequence_leng...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `inputs_embeds`

Occurrences: 80

Context: ...         information on the default strategy.     inputs_embeds (`torch.FloatTensor` of shape`(batch_size, sequen...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `inputs_ids`

Occurrences: 2

Context: ...D `batch_id` and the previously generated tokens `inputs_ids`. This argument is useful                 for con...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `intermediate_act_fn`

Occurrences: 2

Context: ...ig.speech_encoder_intermediate_size)         self.intermediate_act_fn = ACT2FN[act_fn] if isinstance(act_fn, str) else ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `intermediate_dense`

Occurrences: 2

Context: ...ediate_dropout = nn.Dropout(dropout)         self.intermediate_dense = nn.Linear(config.hidden_size, config.speech_enc...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `intermediate_dropout`

Occurrences: 2

Context: ...se config.speech_encoder_hidden_act          self.intermediate_dropout = nn.Dropout(dropout)         self.intermediate_d...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `intermediate_ffn`

Occurrences: 2

Context: ...eamlessM4Tv2ConformerEncoder(config)         self.intermediate_ffn = SeamlessM4Tv2ConformerFeedForward(config, act_f...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ... bool = False,         bias: bool = True,         is_causal: bool = False,         config: Optional[SeamlessM...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ...""Input shape: Batch x Time x Channel"""          is_cross_attention = encoder_hidden_states is not None         batch...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `is_decoder`

Occurrences: 7

Context: ...heads: int,         dropout: float = 0.0,         is_decoder: bool = False,         bias: bool = True,        ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 2

Context: ...rationMixin from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `is_fsdp_managed_module`

Occurrences: 2

Context: ...ed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_module from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `is_next_start_with_space`

Occurrences: 6

Context: ...[batch_id][: subword_lens[batch_id]]              is_next_start_with_space = [                 len(subwords[i + 1]) > 1 and ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `is_punc`

Occurrences: 3

Context: ...in range(len(subwords))             ]             is_punc = [                 len(subwords[i]) == 1        ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...ze, seq_length = hidden_states.shape[:2]          is_updated = False         if past_key_values is not None:  ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...creating this class."             )          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...nn.Conv1d, nn.ConvTranspose1d)):             init.kaiming_normal_(module.weight)             if module.bias is not ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `kernel_size`

Occurrences: 48

Context: ...,             2 * config.hidden_size,             kernel_size=1,             stride=1,             padding=0,  ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `key_length`

Occurrences: 3

Context: ...type == "relative_key":             query_length, key_length = query.shape[2], key.shape[2]              posit...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `key_states`

Occurrences: 7

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `keys_to_check`

Occurrences: 3

Context: ...)             if generate_speech:                 keys_to_check = ["text_decoder_lang_to_code_id", "t2u_lang_code...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `kwargs_speech`

Occurrences: 23

Context: ...tribute kwargs to models     kwargs_text = {}     kwargs_speech = {}     for key, value in kwargs.items():       ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `kwargs_text`

Occurrences: 31

Context: ...her.     """     # attribute kwargs to models     kwargs_text = {}     kwargs_speech = {}     for key, value in...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `lang_code_to_id`

Occurrences: 12

Context: ..._id", "vocoder_lang_code_to_id"]:                 lang_code_to_id = getattr(self.generation_config, key, None)     ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `lang_embed_dim`

Occurrences: 3

Context: ...    model_in_dim = config.unit_embed_dim + config.lang_embed_dim + config.spkr_embed_dim         self.leaky_relu_s...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `lang_id`

Occurrences: 8

Context: ..._ids: torch.LongTensor, speaker_id: torch.Tensor, lang_id: torch.Tensor     ) -> tuple[torch.Tensor]:      ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `language_embedding`

Occurrences: 2

Context: ...er_num_spkrs, config.spkr_embed_dim)         self.language_embedding = nn.Embedding(config.vocoder_num_langs, config.l...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `last_hidden_state`

Occurrences: 31

Context: ...ot masked* or 0         for *masked*     """      last_hidden_state: Optional[torch.FloatTensor] = None     hidden_st...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `layer_idx`

Occurrences: 17

Context: ...ig: Optional[SeamlessM4Tv2Config] = None,         layer_idx: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `layer_norm`

Occurrences: 13

Context: ... config):         super().__init__()         self.layer_norm = nn.LayerNorm(config.feature_projection_input_di...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `layer_norm_eps`

Occurrences: 2

Context: ...m(config.feature_projection_input_dim, eps=config.layer_norm_eps)         self.projection = nn.Linear(config.featu...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `layer_outputs`

Occurrences: 15

Context: ...d zero3 all gpus must run in sync                 layer_outputs = layer(                     hidden_states,      ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `leaky_relu`

Occurrences: 4

Context: ..._states             hidden_states = nn.functional.leaky_relu(hidden_states, self.leaky_relu_slope)            ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `leaky_relu_slope`

Occurrences: 9

Context: ...elf, channels, kernel_size=3, dilation=(1, 3, 5), leaky_relu_slope=0.1):         super().__init__()         self.lea...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `left_max_position_embeddings`

Occurrences: 5

Context: ...beddings_type == "relative_key":             self.left_max_position_embeddings = config.left_max_position_embeddings            ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `linear_k`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.linear_k = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `linear_out`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.linear_out = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `linear_q`

Occurrences: 2

Context: ...f use_position_embeddings else None          self.linear_q = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `linear_v`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.linear_v = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `lm_head`

Occurrences: 18

Context: ... "text_decoder",     ]     _tied_weights_keys = {"lm_head.weight": "model.decoder.embed_tokens.weight"}    ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `lm_logits`

Occurrences: 30

Context: ...       return_dict=return_dict,         )         lm_logits = self.lm_head(outputs[0])          masked_lm_los...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `log_dur_pred`

Occurrences: 4

Context: ...hidden_states          # predict duration         log_dur_pred = self.duration_predictor(char_hidden_states, pad...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `logits_processor`

Occurrences: 6

Context: ...ang=None,         generation_config=None,         logits_processor=None,         stopping_criteria=None,         pre...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `loss_fct`

Occurrences: 12

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             labels = labels....

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `main_input_name`

Occurrences: 9

Context: ...2SpeechEncoder(SeamlessM4Tv2PreTrainedModel):     main_input_name = "input_features"     input_modalities = "audio"...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `make_positions`

Occurrences: 1

Context: ...e ignored. This is modified from fairseq's `utils.make_positions`.          Args:             x: torch.Tensor x:  ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `make_weights`

Occurrences: 3

Context: ...      self.padding_idx = padding_idx         self.make_weights(num_positions + self.offset, embedding_dim, paddi...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `mask_seq_len`

Occurrences: 4

Context: ... shape `(batch, seq_len)`     """     batch_size, mask_seq_len = hidden_states.shape[:2]      indices = torch.ar...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `masked_fill`

Occurrences: 14

Context: ...ones((batch_size, mask_seq_len))      mask = mask.masked_fill(bool_mask, 0)      return mask   # Copied from tr...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...in labels by `pad_token_id`     shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)      ret...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `masked_lm_loss`

Occurrences: 30

Context: ...    lm_logits = self.lm_head(outputs[0])          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `math`

Occurrences: 9

Context: ...Torch SeamlessM4Tv2 model."""  import copy import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `max_len`

Occurrences: 2

Context: ...          batch_size = input_ids.shape[0]         max_len = int(char_count_per_id.sum(1).max().item())     ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...d dimension (sequence_length) is either equal to `max_length` or shorter if all batches finished         early...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `max_pos`

Occurrences: 3

Context: ... )          # expand embeddings if needed         max_pos = self.padding_idx + 1 + seq_len + past_key_value...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...ncoder         self.max_source_positions = config.max_position_embeddings          if not self.is_t2u_encoder:             ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `max_source_positions`

Occurrences: 2

Context: ...self.is_t2u_encoder = is_t2u_encoder         self.max_source_positions = config.max_position_embeddings          if not ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `max_target_positions`

Occurrences: 5

Context: ... self.vocab_size = config.vocab_size         self.max_target_positions = config.max_position_embeddings         embed_sc...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `merge_space_with_prev_subword`

Occurrences: 4

Context: ...       input_ids,         subwords_batch,         merge_space_with_prev_subword=False,         pad_token_id=0,         unk_token_...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `model_in_dim`

Occurrences: 5

Context: ...sM4Tv2Config):         super().__init__()         model_in_dim = config.unit_embed_dim + config.lang_embed_dim +...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...ations.fsdp import is_fsdp_managed_module from ...modeling_attn_mask_utils import _prepare_4d_attention_mask, _prepare_4d_ca...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `modeling_bart`

Occurrences: 3

Context: ...ant to change padding behavior, you should read [`modeling_bart._prepare_decoder_attention_mask`]         and mod...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...n_mask, _prepare_4d_causal_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `modeling_nllb_moe`

Occurrences: 1

Context: ...ghts   # Copied from transformers.models.nllb_moe.modeling_nllb_moe.NllbMoeDenseActDense with NllbMoe->SeamlessM4Tv2,...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `modeling_roberta`

Occurrences: 1

Context: ...hod     # Copied from transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...delOutput,     Wav2Vec2BaseModelOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import Model...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `n_heads`

Occurrences: 1

Context: ...n_scores + attention_mask          # (batch_size, n_heads, seq_length, key_length)         attn_weights = n...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...xpand(-1, mask_seq_len)      mask = hidden_states.new_ones((batch_size, mask_seq_len))      mask = mask.mask...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `new_zeros`

Occurrences: 6

Context: ... right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifted_input_ids[:, 1:] = i...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `nllb_moe`

Occurrences: 1

Context: ... attn_weights   # Copied from transformers.models.nllb_moe.modeling_nllb_moe.NllbMoeDenseActDense with NllbM...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...urn emb.to(torch.get_default_dtype())      @torch.no_grad()     def forward(         self,         input_id...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `norm_hidden_states`

Occurrences: 2

Context: ...hidden states are needed for quantization         norm_hidden_states = self.layer_norm(hidden_states.to(self.layer_nor...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `num_adapter_layers`

Occurrences: 1

Context: ...nformerAdapterLayer(config) for _ in range(config.num_adapter_layers)         )      def forward(self, hidden_states, ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `num_banks`

Occurrences: 4

Context: ...atTensor` of shape `(batch_size, sequence_length, num_banks)`):         Input audio features. This should be ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `num_beams`

Occurrences: 5

Context: ...parameters to generate(), e.g. `.generate(inputs, num_beams=4, do_sample=True)`.          For an overview of ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `num_embeddings`

Occurrences: 10

Context: ...embeddings scale.     """      def __init__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `num_frames`

Occurrences: 2

Context: ...tched, will be of             shape `(batch_size, num_frames,)`. If un-batched, will be of shape `(num_frames,...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `num_heads`

Occurrences: 20

Context: ...onfig.speech_encoder_attention_heads         self.num_heads = config.speech_encoder_attention_heads         s...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `num_kernels`

Occurrences: 5

Context: ...relu_slope = config.leaky_relu_slope         self.num_kernels = len(config.resblock_kernel_sizes)         self....

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `num_positions`

Occurrences: 4

Context: ... config.right_max_position_embeddings             num_positions = self.left_max_position_embeddings + self.right_...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `num_return_sequences`

Occurrences: 9

Context: ...nces          # prepare second generation         num_return_sequences = len(sequences) // batch_size         attention_...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `num_samples`

Occurrences: 3

Context: ...)             unit_ids = torch.multinomial(probs, num_samples=1).view(t2u_logits.shape[0], -1)          output_...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `num_upsamples`

Occurrences: 2

Context: ... = len(config.resblock_kernel_sizes)         self.num_upsamples = len(config.upsample_rates)         self.conv_pr...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `output_attentions`

Occurrences: 124

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: bool = False,     ) -> tuple[torch.Tensor, Optio...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `output_dense`

Occurrences: 2

Context: ...isinstance(act_fn, str) else act_fn          self.output_dense = nn.Linear(config.speech_encoder_intermediate_si...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `output_dropout`

Occurrences: 2

Context: ...termediate_size, config.hidden_size)         self.output_dropout = nn.Dropout(dropout)      def forward(self, hidd...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `output_hidden_states`

Occurrences: 99

Context: ...sk=None,         output_attentions=False,         output_hidden_states=False,         return_dict=True,     ):         a...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `output_modalities`

Occurrences: 3

Context: ...amlessM4Tv2PreTrainedModel, GenerationMixin):     output_modalities = "audio"     _keys_to_ignore_on_load_missing = [...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `output_scores`

Occurrences: 3

Context: ...rn_dict_in_generate"] = True         kwargs_text["output_scores"] = True          text_decoder_input_ids = kwargs...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `output_unit_ids`

Occurrences: 6

Context: ...samples=1).view(t2u_logits.shape[0], -1)          output_unit_ids = unit_ids.detach().clone()          replace_mask...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `pad_sequence`

Occurrences: 2

Context: ...      ]              hidden_states = nn.utils.rnn.pad_sequence(hidden_states, batch_first=True)          return ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `pad_token_id`

Occurrences: 52

Context: ...t def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     S...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `pad_zero`

Occurrences: 9

Context: ...kens as per NLLB "source" tokenizer mode.         pad_zero = t2u_char_count_per_id.new_zeros((t2u_char_count...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `padding_idx`

Occurrences: 39

Context: ...__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed_scale: Optional[float] = 1.0):       ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `padding_mask`

Occurrences: 34

Context: ...extToUnitDecoderOutput(ModelOutput):     r"""     padding_mask (`torch.Tensor` of shape `(batch_size, sequence_l...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `past_key_values`

Occurrences: 61

Context: ...ing token for `decoder_input_ids` generation. If `past_key_values`         is used, optionally only the last `decod...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `past_key_values_length`

Occurrences: 12

Context: ...ts_embeds: Optional[torch.Tensor] = None,         past_key_values_length: int = 0,     ):         if input_ids is not None...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `pos_bias_u`

Occurrences: 2

Context: ...erSelfAttention):             if hasattr(module, "pos_bias_u"):                 init.xavier_uniform_(module.po...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `pos_bias_v`

Occurrences: 2

Context: ...odule.pos_bias_u)             if hasattr(module, "pos_bias_v"):                 init.xavier_uniform_(module.po...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `pos_emb_alpha`

Occurrences: 3

Context: ...pos_emb_alpha_char)             init.ones_(module.pos_emb_alpha)         elif isinstance(module, nn.LayerNorm):  ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `pos_emb_alpha_char`

Occurrences: 3

Context: ...TextToUnitDecoder):             init.ones_(module.pos_emb_alpha_char)             init.ones_(module.pos_emb_alpha)    ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `position_embeddings_type`

Occurrences: 4

Context: ...onfig.speech_encoder_attention_heads         self.position_embeddings_type = config.position_embeddings_type if use_position...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `position_ids`

Occurrences: 5

Context: ...ids. Any padded tokens remain padded.             position_ids = self.create_position_ids_from_input_ids(       ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `position_ids_l`

Occurrences: 2

Context: ...ength = query.shape[2], key.shape[2]              position_ids_l = torch.arange(query_length, dtype=torch.long, de...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `position_ids_r`

Occurrences: 2

Context: ...ice=hidden_states.device).view(-1, 1)             position_ids_r = torch.arange(key_length, dtype=torch.long, devi...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `positional_embedding`

Occurrences: 4

Context: ... self.right_max_position_embeddings)              positional_embedding = self.distance_embedding(distance + self.left_ma...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `post_init`

Occurrences: 13

Context: ...e weights and apply final processing         self.post_init()      def forward(         self,         input_f...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `prefix_allowed_tokens_fn`

Occurrences: 6

Context: ...sor=None,         stopping_criteria=None,         prefix_allowed_tokens_fn=None,         synced_gpus=False,         **kwargs...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `query_key_states`

Occurrences: 4

Context: ...e query/key states can be != value states         query_key_states = hidden_states         value_states = hidden_sta...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...on_embeddings_type == "relative_key":             query_length, key_length = query.shape[2], key.shape[2]       ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...values.is_updated[self.layer_idx] = True          query_states = self.q_proj(hidden_states)         query_states...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ....dtype, device=self.weights.device)          self.register_buffer("weights", emb_weights, persistent=False)      @s...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `relative_key`

Occurrences: 2

Context: ...ut)          if self.position_embeddings_type == "relative_key":             self.left_max_position_embeddings =...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `relative_position_attn_weights`

Occurrences: 2

Context: ...e=query.dtype)  # fp16 compatibility              relative_position_attn_weights = torch.einsum("bhld,lrd->bhlr", query, positiona...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `remove_weight_norm`

Occurrences: 9

Context: ...f.convs2:             weight_norm(layer)      def remove_weight_norm(self):         for layer in self.convs1:         ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `repeat_interleave`

Occurrences: 10

Context: ...s.size(0) == 1:             hidden_states = torch.repeat_interleave(hidden_states, durations.view(-1), dim=1)        ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `replace_mask`

Occurrences: 6

Context: ...put_unit_ids = unit_ids.detach().clone()          replace_mask = (unit_ids == self.config.t2u_eos_token_id) | (~...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `res_state`

Occurrences: 3

Context: ...s = self.upsampler[i](hidden_states)              res_state = self.resblocks[i * self.num_kernels](hidden_sta...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `resblock_dilation_sizes`

Occurrences: 2

Context: ...ation in zip(config.resblock_kernel_sizes, config.resblock_dilation_sizes):                 self.resblocks.append(HifiGanRe...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `resblock_kernel_sizes`

Occurrences: 3

Context: ..._relu_slope         self.num_kernels = len(config.resblock_kernel_sizes)         self.num_upsamples = len(config.upsample...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `residual_conv`

Occurrences: 2

Context: ...layer_norm = nn.LayerNorm(embed_dim)         self.residual_conv = nn.Conv1d(             embed_dim,             2...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `residual_layer_norm`

Occurrences: 2

Context: ...e          # 1. residual convolution         self.residual_layer_norm = nn.LayerNorm(embed_dim)         self.residual_c...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `return_dict`

Occurrences: 101

Context: ...alse,         output_hidden_states=False,         return_dict=True,     ):         all_hidden_states = () if ou...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `return_dict_in_generate`

Occurrences: 7

Context: ...`torch.LongTensor`: A [`~utils.ModelOutput`] (if `return_dict_in_generate=True`             or when `config.return_dict_in_...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `return_intermediate_token_ids`

Occurrences: 15

Context: ...input_ids: Optional[torch.Tensor] = None,         return_intermediate_token_ids: Optional[bool] = None,         tgt_lang: Optiona...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `right_max_position_embeddings`

Occurrences: 4

Context: ...fig.left_max_position_embeddings             self.right_max_position_embeddings = config.right_max_position_embeddings           ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...* pad - dilation * (kernel_size - 1) - 1, stride, rounding_mode="floor") + 1             )          def _transpos...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `scale_embedding`

Occurrences: 3

Context: ...     embed_scale = math.sqrt(embed_dim) if config.scale_embedding else 1.0              self.embed_tokens = Seamles...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `self_attn`

Occurrences: 10

Context: ...f_attn_dropout = nn.Dropout(dropout)         self.self_attn = SeamlessM4Tv2ConformerSelfAttention(config)    ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `self_attn_conv`

Occurrences: 2

Context: ...layer_norm = nn.LayerNorm(embed_dim)         self.self_attn_conv = nn.Conv1d(             embed_dim,             2...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `self_attn_dropout`

Occurrences: 4

Context: ...layer_norm = nn.LayerNorm(embed_dim)         self.self_attn_dropout = nn.Dropout(dropout)         self.self_attn = Se...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 10

Context: ...rd(config)          # Self-Attention         self.self_attn_layer_norm = nn.LayerNorm(embed_dim)         self.self_attn_...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `self_attn_weights`

Occurrences: 4

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `seq_len`

Occurrences: 33

Context: ...  Computes an attention mask of the form `(batch, seq_len)` with an attention for each element in the batch...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...der_hidden_states is not None         batch_size, seq_length = hidden_states.shape[:2]          is_updated = F...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `seq_lens`

Occurrences: 25

Context: ...e_new_attention_mask(hidden_states: torch.Tensor, seq_lens: torch.Tensor):     """     Computes an attention...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `sequence_len`

Occurrences: 9

Context: ...nk_size - 1` previous chunks.         """         sequence_len = hidden_states.shape[1]          chunk_indices =...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `sequence_length`

Occurrences: 41

Context: ...tures (`torch.FloatTensor` of shape `(batch_size, sequence_length, num_banks)`):         Input audio features. This...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `set_input_embeddings`

Occurrences: 11

Context: ...m4t.SeamlessM4TTextToUnitForConditionalGeneration.set_input_embeddings     def set_input_embeddings(self, value):       ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `set_modality`

Occurrences: 6

Context: ...amless_m4t.modeling_seamless_m4t.SeamlessM4TModel.set_modality     def set_modality(self, modality="text"):     ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `shift_tokens_right`

Occurrences: 7

Context: ...opied from transformers.models.bart.modeling_bart.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, p...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ...ift input ids one token to the right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifte...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `skip_the_layer`

Occurrences: 3

Context: ...dropout_probability = torch.rand([])              skip_the_layer = self.training and dropout_probability < self.co...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `speaker_embedding`

Occurrences: 2

Context: ...n_vocab_size, config.unit_embed_dim)         self.speaker_embedding = nn.Embedding(config.vocoder_num_spkrs, config.s...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `speaker_id`

Occurrences: 22

Context: ...forward with SeamlessM4T->SeamlessM4Tv2, spkr_id->speaker_id     def forward(         self, input_ids: torch.L...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `speech_do_sample`

Occurrences: 3

Context: ...ample, calling `.generate(input_ids, num_beams=4, speech_do_sample=True)` will successively perform         beam-sea...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `speech_encoder`

Occurrences: 16

Context: ...e_on_load_missing = [         "vocoder",         "speech_encoder",         "text_encoder",         "text_decoder",...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `speech_encoder_attention_heads`

Occurrences: 2

Context: ...    self.head_size = config.hidden_size // config.speech_encoder_attention_heads         self.num_heads = config.speech_encoder_at...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `speech_encoder_chunk_size`

Occurrences: 6

Context: ...k. If a left chunk overlap is specified         (`speech_encoder_chunk_size` in the configuration), the attention mask is adj...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `speech_encoder_dropout`

Occurrences: 7

Context: ...en_size)         self.dropout = nn.Dropout(config.speech_encoder_dropout)      def forward(self, hidden_states):         #...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `speech_encoder_hidden_act`

Occurrences: 2

Context: ...act_fn = act_fn if act_fn is not None else config.speech_encoder_hidden_act          self.intermediate_dropout = nn.Dropout(d...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `speech_encoder_intermediate_size`

Occurrences: 2

Context: ...iate_dense = nn.Linear(config.hidden_size, config.speech_encoder_intermediate_size)         self.intermediate_act_fn = ACT2FN[act_fn...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `speech_encoder_layerdrop`

Occurrences: 1

Context: ...lf.training and dropout_probability < self.config.speech_encoder_layerdrop             if not skip_the_layer or synced_gpus:...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `speech_encoder_layers`

Occurrences: 2

Context: ...nformerEncoderLayer(config) for _ in range(config.speech_encoder_layers)]         )          self.layer_norm = nn.LayerNo...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `speech_encoder_left_chunk_num`

Occurrences: 2

Context: ...ull_like(chunk_indices, 0)         if self.config.speech_encoder_left_chunk_num >= 0:             start_indices = (chunk_indices ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `spkr_embed_dim`

Occurrences: 3

Context: ...g.unit_embed_dim + config.lang_embed_dim + config.spkr_embed_dim         self.leaky_relu_slope = config.leaky_relu...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `spkr_id`

Occurrences: 1

Context: ...eHifiGan.forward with SeamlessM4T->SeamlessM4Tv2, spkr_id->speaker_id     def forward(         self, input_...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `src_len`

Occurrences: 4

Context: ...      attention mask of size `(batch, 1, tgt_len, src_len)` where padding elements are indicated by very   ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `src_seq_len`

Occurrences: 2

Context: ...        # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepare_4d_attenti...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `start_indices`

Occurrences: 7

Context: ...config.speech_encoder_chunk_size).long()          start_indices = torch.full_like(chunk_indices, 0)         if se...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `stopping_criteria`

Occurrences: 6

Context: ...nfig=None,         logits_processor=None,         stopping_criteria=None,         prefix_allowed_tokens_fn=None,     ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `sub_sampled_lengths`

Occurrences: 12

Context: ...       if attention_mask is not None:             sub_sampled_lengths = self._compute_sub_sample_lengths_from_attention...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `subword_idx`

Occurrences: 5

Context: ...(len(subwords))             ]             for i, (subword_idx, subword) in enumerate(zip(subword_indices, subwo...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `subword_indices`

Occurrences: 4

Context: ...ut the tensor till the padding index.             subword_indices = input_ids[batch_id, : subword_lens[batch_id]]  ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `subword_lens`

Occurrences: 6

Context: ... = input_ids.new_zeros(input_ids.size())          subword_lens = input_ids.ne(pad_token_id).sum(1)          for ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `subwords_batch`

Occurrences: 10

Context: ...tch_size, sequence_len = input_ids.shape          subwords_batch = []         for batch_id in range(batch_size):  ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...fig     base_model_prefix = "seamless_m4t_v2"     supports_gradient_checkpointing = True     _no_split_modules = [         "Seamles...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `synced_gpus`

Occurrences: 8

Context: ...den_states = self.dropout(hidden_states)          synced_gpus = is_deepspeed_zero3_enabled() or is_fsdp_managed...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `target_sequence_length`

Occurrences: 2

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):         Indices of decoder input ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `text_decoder`

Occurrences: 33

Context: ...speech_encoder",         "text_encoder",         "text_decoder",     ]     _tied_weights_keys = {"lm_head.weight...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `text_decoder_input_ids`

Occurrences: 23

Context: ...oderDecoderOutput`]         """         # prepare text_decoder_input_ids         text_decoder_input_ids = kwargs.pop("deco...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `text_decoder_lang_to_code_id`

Occurrences: 17

Context: ...              if hasattr(self.generation_config, "text_decoder_lang_to_code_id"):                 # also accept __xxx__         ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `text_encoder`

Occurrences: 18

Context: ...    "vocoder",         "speech_encoder",         "text_encoder",         "text_decoder",     ]     _tied_weights...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `text_generation_output`

Occurrences: 10

Context: ...der_input_ids          # first generation         text_generation_output = super().generate(input_ids, **kwargs_text)     ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `text_tgt_lang_id`

Occurrences: 10

Context: ...s priority over decoder input ids                 text_tgt_lang_id = self.generation_config.text_decoder_lang_to_cod...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `text_to_units`

Occurrences: 1

Context: ... "You cannot pass input_ids to the encoder of the text_to_units model. Pass inputs_embeds instead."             )...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `tgt_lang`

Occurrences: 69

Context: ...ower than `config.vocoder_num_spkrs`.             tgt_lang (`str`, *optional*):                 The language...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `tgt_len`

Occurrences: 6

Context: ...tn_output = attn_output.view(bsz, self.num_heads, tgt_len, self.head_dim) ?         context_states = contex...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `tgt_seq_len`

Occurrences: 2

Context: ...ot None:             # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepa...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...deepcopy(config)         for param, val in config.to_dict().items():             if param.startswith("t2u_"...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `to_drop`

Occurrences: 3

Context: ...co/papers/1909.11556 for description)             to_drop = False             if self.training:            ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `torch`

Occurrences: 302

Context: ...aclass from typing import Optional, Union  import torch from torch import Tensor, nn from torch.nn import...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `torch.nn`

Occurrences: 4

Context: ...n  import torch from torch import Tensor, nn from torch.nn import CrossEntropyLoss  from ... import initiali...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.bart.modeling_bart.BartAttention.__init__`

Occurrences: 1

Context: ...tion Is All You Need' paper"""      # Copied from transformers.models.bart.modeling_bart.BartAttention.__init__ with Bart->SeamlessM4Tv2     def __init__(       ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.bart.modeling_bart.shift_tokens_right`

Occurrences: 1

Context: ...########## UTILS ################   # Copied from transformers.models.bart.modeling_bart.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, p...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.m2m_100.modeling_m2m_100.M2M100ScaledWordEmbedding`

Occurrences: 1

Context: ...ITS related code ################   # Copied from transformers.models.m2m_100.modeling_m2m_100.M2M100ScaledWordEmbedding with M2M100->SeamlessM4Tv2 class SeamlessM4Tv2Sca...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.m2m_100.modeling_m2m_100.M2M100SinusoidalPositionalEmbedding`

Occurrences: 1

Context: ...ard(input_ids) * self.embed_scale   # Copied from transformers.models.m2m_100.modeling_m2m_100.M2M100SinusoidalPositionalEmbedding with M2M100->SeamlessM4Tv2 class SeamlessM4Tv2Sin...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.nllb_moe.modeling_nllb_moe.NllbMoeDenseActDense`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.nllb_moe.modeling_nllb_moe.NllbMoeDenseActDense with NllbMoe->SeamlessM4Tv2,DenseActDense->FeedFo...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_ids`

Occurrences: 1

Context: ...alues_length      @staticmethod     # Copied from transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_ids     def create_position_ids_from_input_ids(input_...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TCodeHifiGan._get_dur_output_lengths`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TCodeHifiGan._get_dur_output_lengths     def _get_dur_output_lengths(self, input_ids, ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TCodeHifiGan._get_output_hifigan_lengths`

Occurrences: 1

Context: ...)          return unit_lengths      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TCodeHifiGan._get_output_hifigan_lengths     def _get_output_hifigan_lengths(self, input_l...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TCodeHifiGan.apply_weight_norm`

Occurrences: 1

Context: ... return hidden_states, lengths      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TCodeHifiGan.apply_weight_norm     def apply_weight_norm(self):         weight_n...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TCodeHifiGan.forward`

Occurrences: 1

Context: ...          return input_lengths      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TCodeHifiGan.forward with SeamlessM4T->SeamlessM4Tv2, spkr_id->speaker...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TCodeHifiGan.remove_weight_norm`

Occurrences: 1

Context: ..._norm(self.hifi_gan.conv_post)      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TCodeHifiGan.remove_weight_norm     def remove_weight_norm(self):         nn.util...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TConformerAdapter`

Occurrences: 1

Context: ...ual          return hidden_states   # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TConformerAdapter with SeamlessM4T->SeamlessM4Tv2 class SeamlessM4T...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TConformerAdapterLayer`

Occurrences: 1

Context: ...ns=all_self_attentions,         )   # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TConformerAdapterLayer with SeamlessM4T->SeamlessM4Tv2 class SeamlessM4T...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TConformerFeatureProjection.__init__`

Occurrences: 1

Context: ...erFeatureProjection(nn.Module):     # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TConformerFeatureProjection.__init__     def __init__(self, config):         super()._...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TConformerFeedForward`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TConformerFeedForward with SeamlessM4T->SeamlessM4Tv2 class SeamlessM4T...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TDecoder`

Occurrences: 1

Context: ...mlessM4Tv2DecoderLayer`].     """ ) # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TDecoder with SeamlessM4T->SeamlessM4Tv2 class SeamlessM4T...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TDecoderLayer`

Occurrences: 1

Context: ...weights,)          return outputs   # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TDecoderLayer with SeamlessM4T->SeamlessM4Tv2 class SeamlessM4T...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TEncoder`

Occurrences: 1

Context: ...mlessM4Tv2EncoderLayer`].     """ ) # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TEncoder with SeamlessM4T->SeamlessM4Tv2 class SeamlessM4T...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TEncoderLayer`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TEncoderLayer with SeamlessM4T->SeamlessM4Tv2 class SeamlessM4T...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToSpeech.__init__`

Occurrences: 1

Context: ...kens.weight": "shared.weight"}      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToSpeech.__init__ with SeamlessM4T->SeamlessM4Tv2     def __init__(...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToSpeech.forward`

Occurrences: 1

Context: ...LESS_M4T_V2_COMMON_CUSTOM_ARGS)     # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToSpeech.forward with SeamlessM4T->SeamlessM4Tv2     def forward( ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToSpeech.get_decoder`

Occurrences: 1

Context: ...    return self.speech_encoder      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToSpeech.get_decoder     def get_decoder(self):         return self.te...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToSpeech.get_encoder`

Occurrences: 1

Context: ...nfig)         self.post_init()      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToSpeech.get_encoder     def get_encoder(self):         return self.sp...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToSpeech.get_input_embeddings`

Occurrences: 1

Context: ...      return self.text_decoder      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToSpeech.get_input_embeddings     def get_input_embeddings(self):         retur...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToSpeech.set_input_embeddings`

Occurrences: 1

Context: ...self.text_decoder.embed_tokens      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToSpeech.set_input_embeddings     def set_input_embeddings(self, value):       ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToText.__init__`

Occurrences: 1

Context: ...eight": "shared.weight",     }      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToText.__init__ with SeamlessM4T->SeamlessM4Tv2     def __init__(...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToText.forward`

Occurrences: 1

Context: ...LESS_M4T_V2_COMMON_CUSTOM_ARGS)     # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToText.forward     def forward(         self,         input_feat...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToText.generate`

Occurrences: 1

Context: ..._outputs.attentions,         )      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToText.generate     def generate(         self,         input_fea...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToText.get_decoder`

Occurrences: 1

Context: ...    return self.speech_encoder      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToText.get_decoder     def get_decoder(self):         return self.te...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToText.get_encoder`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToText.get_encoder     def get_encoder(self):         return self.sp...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToText.get_input_embeddings`

Occurrences: 1

Context: ...      return self.text_decoder      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToText.get_input_embeddings     def get_input_embeddings(self):         retur...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToText.set_input_embeddings`

Occurrences: 1

Context: ...self.text_decoder.embed_tokens      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForSpeechToText.set_input_embeddings     def set_input_embeddings(self, value):       ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForTextToSpeech.__init__`

Occurrences: 1

Context: ...eight": "shared.weight",     }      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForTextToSpeech.__init__ with SeamlessM4T->SeamlessM4Tv2     def __init__(...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForTextToSpeech.forward`

Occurrences: 1

Context: ...LESS_M4T_V2_COMMON_CUSTOM_ARGS)     # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForTextToSpeech.forward with SeamlessM4T->SeamlessM4Tv2     def forward( ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForTextToSpeech.get_decoder`

Occurrences: 1

Context: ...      return self.text_encoder      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForTextToSpeech.get_decoder     def get_decoder(self):         return self.te...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForTextToSpeech.get_encoder`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForTextToSpeech.get_encoder     def get_encoder(self):         return self.te...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForTextToSpeech.get_input_embeddings`

Occurrences: 1

Context: ...      return self.text_decoder      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForTextToSpeech.get_input_embeddings     def get_input_embeddings(self):         retur...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForTextToSpeech.set_input_embeddings`

Occurrences: 1

Context: ...self.text_decoder.embed_tokens      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForTextToSpeech.set_input_embeddings     def set_input_embeddings(self, value):       ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForTextToText`

Occurrences: 1

Context: ...ich can be used for T2TT.     """ ) # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TForTextToText with SeamlessM4T->SeamlessM4Tv2,SeamlessM4Tv2Toke...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TGenerationOutput`

Occurrences: 1

Context: ...ssM4Tv2ForTextToSpeech`].     """ ) # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TGenerationOutput with SeamlessM4T->SeamlessM4Tv2 class SeamlessM4T...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4THifiGan`

Occurrences: 1

Context: ...roj(hidden_states).squeeze(dim=2)   # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4THifiGan with SeamlessM4T->SeamlessM4Tv2 class SeamlessM4T...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TModel.__init__`

Occurrences: 1

Context: ...eight": "shared.weight",     }      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TModel.__init__ with SeamlessM4T->SeamlessM4Tv2     def __init__(...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TModel.forward`

Occurrences: 1

Context: ...LESS_M4T_V2_COMMON_CUSTOM_ARGS)     # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TModel.forward with SeamlessM4T->SeamlessM4Tv2     def forward( ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TModel.get_encoder`

Occurrences: 1

Context: ... must be `text` or `speech`.")      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TModel.get_encoder     def get_encoder(self):         if self.curren...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TModel.get_input_embeddings`

Occurrences: 1

Context: ...    return self.speech_encoder      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TModel.get_input_embeddings     def get_input_embeddings(self):         retur...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TModel.set_input_embeddings`

Occurrences: 1

Context: ...self.text_decoder.embed_tokens      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TModel.set_input_embeddings     def set_input_embeddings(self, value):       ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TModel.set_modality`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TModel.set_modality     def set_modality(self, modality="text"):     ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TPreTrainedModel._compute_sub_sample_lengths_from_attention_mask`

Occurrences: 1

Context: ...iform_(module.bias, a=-k, b=k)      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TPreTrainedModel._compute_sub_sample_lengths_from_attention_mask     def _compute_sub_sample_lengths_from_attentio...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TSpeechEncoder`

Occurrences: 1

Context: ...2ConformerEncoderLayer`].     """ ) # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TSpeechEncoder with SeamlessM4T->SeamlessM4Tv2 class SeamlessM4T...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TTextToUnitForConditionalGeneration.__init__`

Occurrences: 1

Context: ....decoder.embed_tokens.weight"}      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TTextToUnitForConditionalGeneration.__init__ with SeamlessM4T->SeamlessM4Tv2     def __init__(...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TTextToUnitForConditionalGeneration.get_decoder`

Occurrences: 1

Context: ...     return self.model.encoder      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TTextToUnitForConditionalGeneration.get_decoder     def get_decoder(self):         return self.mo...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TTextToUnitForConditionalGeneration.get_encoder`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TTextToUnitForConditionalGeneration.get_encoder     def get_encoder(self):         return self.mo...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TTextToUnitForConditionalGeneration.get_input_embeddings`

Occurrences: 1

Context: ...     return self.model.decoder      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TTextToUnitForConditionalGeneration.get_input_embeddings     def get_input_embeddings(self):         retur...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TTextToUnitForConditionalGeneration.set_input_embeddings`

Occurrences: 1

Context: ...elf.model.decoder.embed_tokens      # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TTextToUnitForConditionalGeneration.set_input_embeddings     def set_input_embeddings(self, value):       ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TTextToUnitModel.__init__`

Occurrences: 1

Context: ...(SeamlessM4Tv2PreTrainedModel):     # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.SeamlessM4TTextToUnitModel.__init__ with SeamlessM4T->SeamlessM4Tv2, Decoder->TextToU...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.seamless_m4t.modeling_seamless_m4t.format_speech_generation_kwargs`

Occurrences: 1

Context: ...ll(bool_mask, 0)      return mask   # Copied from transformers.models.seamless_m4t.modeling_seamless_m4t.format_speech_generation_kwargs with SeamlessM4T->SeamlessM4Tv2 def format_speech...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.speecht5.modeling_speecht5.HifiGanResidualBlock`

Occurrences: 1

Context: ...DER related code ################   # Copied from transformers.models.speecht5.modeling_speecht5.HifiGanResidualBlock class HifiGanResidualBlock(nn.Module):     def __...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `transformers.models.wav2vec2_conformer.modeling_wav2vec2_conformer.Wav2Vec2ConformerEncoderLayer.__init__`

Occurrences: 1

Context: ...gface.co/papers/2005.08100."""      # Copied from transformers.models.wav2vec2_conformer.modeling_wav2vec2_conformer.Wav2Vec2ConformerEncoderLayer.__init__ with Wav2Vec2->SeamlessM4Tv2, attention_dropout->...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `type_as`

Occurrences: 2

Context: ... incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past_key_values_length) * mask         re...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `unit_embed_dim`

Occurrences: 4

Context: ... super().__init__()         model_in_dim = config.unit_embed_dim + config.lang_embed_dim + config.spkr_embed_dim  ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `unit_embedding`

Occurrences: 2

Context: ...dim, kernel_size, var_pred_dropout)          self.unit_embedding = nn.Embedding(config.unit_hifi_gan_vocab_size, c...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `unit_hifi_gan_vocab_size`

Occurrences: 1

Context: ...        self.unit_embedding = nn.Embedding(config.unit_hifi_gan_vocab_size, config.unit_embed_dim)         self.speaker_embe...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `unit_ids`

Occurrences: 39

Context: ...wargs_speech.get("do_sample", False):             unit_ids = t2u_logits.argmax(dim=-1)         else:        ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `unit_lengths`

Occurrences: 8

Context: ...gth after the duration layer.         """         unit_lengths = (input_ids != self.pad_token_id).sum(1)        ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `unit_sequence_length`

Occurrences: 2

Context: ...uences (`torch.LongTensor` of shape `(batch_size, unit_sequence_length)`, *optional*):         The generated translated ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `unit_sequences`

Occurrences: 5

Context: ...shed         early due to the `eos_token_id`.     unit_sequences (`torch.LongTensor` of shape `(batch_size, unit_s...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `unk_token_id`

Occurrences: 8

Context: ...ev_subword=False,         pad_token_id=0,         unk_token_id=1,         space="▁",     ):         """         ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `upsample_initial_channel`

Occurrences: 4

Context: ...v1d(             model_in_dim,             config.upsample_initial_channel,             kernel_size=7,             stride=1,...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `upsample_kernel_sizes`

Occurrences: 2

Context: ...e) in enumerate(zip(config.upsample_rates, config.upsample_kernel_sizes)):             self.upsampler.append(            ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `upsample_rate`

Occurrences: 6

Context: ... self.upsampler = nn.ModuleList()         for i, (upsample_rate, kernel_size) in enumerate(zip(config.upsample_ra...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `upsample_rates`

Occurrences: 4

Context: ...el_sizes)         self.num_upsamples = len(config.upsample_rates)         self.conv_pre = nn.Conv1d(             m...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `use_cache`

Occurrences: 63

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = True,         cache_position: O...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `use_position_embeddings`

Occurrences: 3

Context: ...beddings.     """      def __init__(self, config, use_position_embeddings=True):         super().__init__()          self.h...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `use_return_dict`

Occurrences: 11

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_features is None:             r...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `value_states`

Occurrences: 13

Context: ...         query_key_states = hidden_states         value_states = hidden_states          # project query_key_stat...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `var_pred_dropout`

Occurrences: 5

Context: ..._init__(self, embed_dim, hidden_dim, kernel_size, var_pred_dropout):         super().__init__()          self.conv1 ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `variance_pred_dropout`

Occurrences: 1

Context: ...ariance_predictor_kernel_size,             config.variance_pred_dropout,         )          self.embed_positions = Seamle...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `variance_predictor_embed_dim`

Occurrences: 1

Context: ...eamlessM4Tv2VariancePredictor(             config.variance_predictor_embed_dim,             config.variance_predictor_hidden_dim...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `variance_predictor_hidden_dim`

Occurrences: 1

Context: ....variance_predictor_embed_dim,             config.variance_predictor_hidden_dim,             config.variance_predictor_kernel_siz...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `variance_predictor_kernel_size`

Occurrences: 2

Context: ...variance_predictor_hidden_dim,             config.variance_predictor_kernel_size,             config.variance_pred_dropout,       ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `vocab_size`

Occurrences: 35

Context: ...sM4Tv2ScaledWordEmbedding(                 config.vocab_size, embed_dim, self.padding_idx, embed_scale=embed_s...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `vocoder_lang_code_to_id`

Occurrences: 6

Context: ...decoder_lang_to_code_id", "t2u_lang_code_to_id", "vocoder_lang_code_to_id"]:                 lang_code_to_id = getattr(self...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `vocoder_num_langs`

Occurrences: 1

Context: ...    self.language_embedding = nn.Embedding(config.vocoder_num_langs, config.lang_embed_dim)          self.hifi_gan = ...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `vocoder_num_spkrs`

Occurrences: 5

Context: ...     self.speaker_embedding = nn.Embedding(config.vocoder_num_spkrs, config.spkr_embed_dim)         self.language_emb...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `vocoder_offset`

Occurrences: 3

Context: ...2u_pad_token_id, unit_ids, unit_ids - self.config.vocoder_offset         )          vocoder_tgt_lang_id = self.gen...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `vocoder_tgt_lang_id`

Occurrences: 12

Context: ...s - self.config.vocoder_offset         )          vocoder_tgt_lang_id = self.generation_config.vocoder_lang_code_to_id....

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `warning_once`

Occurrences: 3

Context: ...x is None and self.is_decoder:             logger.warning_once(                 f"Instantiating a decoder {self....

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `waveform_lengths`

Occurrences: 17

Context: ... final audio waveform predicted by the model.     waveform_lengths (`torch.IntTensor` of shape `(batch_size,)`, *opt...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `weight_norm`

Occurrences: 15

Context: ...n) // 2      def apply_weight_norm(self):         weight_norm = nn.utils.weight_norm         if hasattr(nn.util...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

### `xavier_uniform_`

Occurrences: 2

Context: ...sattr(module, "pos_bias_u"):                 init.xavier_uniform_(module.pos_bias_u)             if hasattr(module,...

[View in documentation](modeling_seamless_m4t_v2.py_docs.md)

