# Keywords: modeling_seamless_m4t.py

**File**: `src/transformers/models/seamless_m4t/modeling_seamless_m4t.py`
**Keywords extracted**: 497

---

## Keyword Index

### `ACT2FN`

Occurrences: 6

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...abulary.          Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `BartAttention`

Occurrences: 1

Context: ...opied from transformers.models.bart.modeling_bart.BartAttention.__init__ with Bart->SeamlessM4T     def __init__(...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `BaseModelOutput`

Occurrences: 22

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,     Seq2SeqLMOutput,     Seq2SeqModelOutput,    ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `Cache`

Occurrences: 12

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 7

Context: ...from torch import Tensor, nn from torch.nn import CrossEntropyLoss  from ... import initialization as init from ...a...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `DeepSpeed`

Occurrences: 2

Context: ...th                 `FullyShardedDataParallel` and DeepSpeed ZeRO Stage 3).             kwargs (`dict[str, Any...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `DenseActDense`

Occurrences: 1

Context: ...oe.NllbMoeDenseActDense with NllbMoe->SeamlessM4T,DenseActDense->FeedForwardNetwork, d_model->hidden_size class S...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `FeedForwardNetwork`

Occurrences: 1

Context: ...ActDense with NllbMoe->SeamlessM4T,DenseActDense->FeedForwardNetwork, d_model->hidden_size class SeamlessM4TFeedForwar...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `FloatTensor`

Occurrences: 56

Context: ...MON_CUSTOM_ARGS = r"""     input_features (`torch.FloatTensor` of shape `(batch_size, sequence_length, num_bank...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `FullyShardedDataParallel`

Occurrences: 2

Context: ...needed to avoid deadlocking with                 `FullyShardedDataParallel` and DeepSpeed ZeRO Stage 3).             kwargs ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `GatheredParameters`

Occurrences: 1

Context: ...import deepspeed              with deepspeed.zero.GatheredParameters(self.conv.weight, modifier_rank=0):              ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `GenerateBeamEncoderDecoderOutput`

Occurrences: 2

Context: ...rDecoderOutput`],                 - [`~generation.GenerateBeamEncoderDecoderOutput`]         """         # prepare text_decoder_inpu...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `GenerateEncoderDecoderOutput`

Occurrences: 2

Context: ...tput`] types are:                 - [`~generation.GenerateEncoderDecoderOutput`],                 - [`~generation.GenerateBeamEn...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `GenerationConfig`

Occurrences: 4

Context: ...tion.             generation_config (`~generation.GenerationConfig`, *optional*):                 The generation con...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `GenerationMixin`

Occurrences: 10

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...integrations.deepspeed import is_deepspee...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 4

Context: ..._attention_mask, ) from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `HiFi`

Occurrences: 1

Context: ...   @auto_docstring(     custom_intro="""     Code HiFi-GAN vocoder as described in this [repository](htt...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `HifiGanResidualBlock`

Occurrences: 3

Context: ...om transformers.models.speecht5.modeling_speecht5.HifiGanResidualBlock class HifiGanResidualBlock(nn.Module):     def __...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `IntTensor`

Occurrences: 2

Context: ...dicted by the model.     waveform_lengths (`torch.IntTensor` of shape `(batch_size,)`, *optional*):         T...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `LayerDrop`

Occurrences: 3

Context: ...dden_states + (hidden_states,)              # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `LayerNorm`

Occurrences: 21

Context: ...  super().__init__()         self.layer_norm = nn.LayerNorm(config.feature_projection_input_dim, eps=config.l...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `LogitsProcessorList`

Occurrences: 2

Context: ...terize generation.             logits_processor (`LogitsProcessorList`, *optional*):                 Custom logits proc...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `LongTensor`

Occurrences: 50

Context: ...ll__`] for details.     decoder_input_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`,...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `MBart`

Occurrences: 1

Context: ...r_outputs.attentions,         )   # inspired from MBart and NllbMoe @auto_docstring(     custom_intro="""...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `ModelOutput`

Occurrences: 11

Context: ...utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from .configuration_seam...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `ModuleList`

Occurrences: 8

Context: ....speech_encoder_dropout)         self.layers = nn.ModuleList(             [SeamlessM4TConformerEncoderLayer(co...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `NllbMoe`

Occurrences: 2

Context: ...b_moe.modeling_nllb_moe.NllbMoeDenseActDense with NllbMoe->SeamlessM4T,DenseActDense->FeedForwardNetwork, d...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `NllbMoeDenseActDense`

Occurrences: 1

Context: ...om transformers.models.nllb_moe.modeling_nllb_moe.NllbMoeDenseActDense with NllbMoe->SeamlessM4T,DenseActDense->FeedForw...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `Optional`

Occurrences: 169

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import Tensor, nn...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...2BaseModelOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 10

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and         [`PreTrainedTokenizer.__call...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch SeamlessM4T model."""  import copy import math fr...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `RobertaEmbeddings`

Occurrences: 1

Context: ...from transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_ids     def create...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TAttention`

Occurrences: 4

Context: ... incremental_indices.long() + padding_idx   class SeamlessM4TAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TCodeHifiGan`

Occurrences: 5

Context: ...bookresearch/speech-resynthesis).     """ ) class SeamlessM4TCodeHifiGan(PreTrainedModel):     config: SeamlessM4TConfig  ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TConfig`

Occurrences: 16

Context: ..., logging from .configuration_seamless_m4t import SeamlessM4TConfig   logger = logging.get_logger(__name__)  SEAMLESS...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TConformerAdapter`

Occurrences: 2

Context: ... + residual          return hidden_states   class SeamlessM4TConformerAdapter(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TConformerAdapterLayer`

Occurrences: 2

Context: ...attentions=all_self_attentions,         )   class SeamlessM4TConformerAdapterLayer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TConformerConvolutionModule`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class SeamlessM4TConformerConvolutionModule(nn.Module):     """Convolution block used in the ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TConformerEncoder`

Occurrences: 2

Context: ...        return hidden_states, attn_weigts   class SeamlessM4TConformerEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TConformerEncoderLayer`

Occurrences: 4

Context: ...rt(self.head_size)          return scores   class SeamlessM4TConformerEncoderLayer(GradientCheckpointingLayer):     """Conformer blo...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TConformerFeatureProjection`

Occurrences: 3

Context: ..._pad_remove]         return hidden_states   class SeamlessM4TConformerFeatureProjection(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TConformerFeedForward`

Occurrences: 5

Context: ...dden_states)         return hidden_states   class SeamlessM4TConformerFeedForward(nn.Module):     def __init__(self, config, act_fn...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TConformerPositionalConvEmbedding`

Occurrences: 2

Context: ...tract_activation->speech_encoder_hidden_act class SeamlessM4TConformerPositionalConvEmbedding(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TConformerRelPositionalEmbedding`

Occurrences: 2

Context: ...itionalEmbedding with Wav2Vec2->SeamlessM4T class SeamlessM4TConformerRelPositionalEmbedding(nn.Module):     """Relative positional encoding m...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TConformerRotaryPositionalEmbedding`

Occurrences: 2

Context: ...ntion_heads->speech_encoder_attention_heads class SeamlessM4TConformerRotaryPositionalEmbedding(nn.Module):     """Rotary positional embedding   ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TConformerSamePadLayer`

Occurrences: 2

Context: ...nv, name="weight", dim=2)          self.padding = SeamlessM4TConformerSamePadLayer(config.num_conv_pos_embeddings)         self.acti...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TConformerSelfAttention`

Occurrences: 5

Context: ...nspose(1, 2)         return hidden_states   class SeamlessM4TConformerSelfAttention(nn.Module):     """Construct a SeamlessM4TConform...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TDecoder`

Occurrences: 8

Context: ...is a [`SeamlessM4TDecoderLayer`].     """ ) class SeamlessM4TDecoder(SeamlessM4TPreTrainedModel):     def __init__(   ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TDecoderLayer`

Occurrences: 4

Context: ...= (attn_weights,)          return outputs   class SeamlessM4TDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TEncoder`

Occurrences: 6

Context: ...is a [`SeamlessM4TEncoderLayer`].     """ ) class SeamlessM4TEncoder(SeamlessM4TPreTrainedModel):     def __init__(   ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TEncoderLayer`

Occurrences: 4

Context: ...dden_states)         return hidden_states   class SeamlessM4TEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TFeedForwardNetwork`

Occurrences: 3

Context: ...e->FeedForwardNetwork, d_model->hidden_size class SeamlessM4TFeedForwardNetwork(nn.Module):     def __init__(self, config: Seamle...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TForSpeechToSpeech`

Occurrences: 3

Context: ...xtToText`],     [`SeamlessM4TForTextToSpeech`], [`SeamlessM4TForSpeechToSpeech`] and [`SeamlessM4TForTextToSpeech`].     """ ) c...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TForSpeechToText`

Occurrences: 5

Context: ...ormer which can be used for S2TT.     """ ) class SeamlessM4TForSpeechToText(SeamlessM4TPreTrainedModel, GenerationMixin):    ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TForTextToSpeech`

Occurrences: 4

Context: ...ssM4TModel`], [`SeamlessM4TForTextToText`],     [`SeamlessM4TForTextToSpeech`], [`SeamlessM4TForSpeechToSpeech`] and [`Seamles...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TForTextToText`

Occurrences: 6

Context: ...he generated outputs from [`SeamlessM4TModel`], [`SeamlessM4TForTextToText`],     [`SeamlessM4TForTextToSpeech`], [`Seamless...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TGenerationOutput`

Occurrences: 13

Context: ...d [`SeamlessM4TForTextToSpeech`].     """ ) class SeamlessM4TGenerationOutput(ModelOutput):     r"""     waveform (`torch.Float...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4THifiGan`

Occurrences: 3

Context: ...n self.proj(hidden_states).squeeze(dim=2)   class SeamlessM4THifiGan(nn.Module):     def __init__(self, config: Seamle...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TModel`

Occurrences: 3

Context: ..."     Class defining the generated outputs from [`SeamlessM4TModel`], [`SeamlessM4TForTextToText`],     [`SeamlessM4...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TPreTrainedModel`

Occurrences: 12

Context: ...ted code ################   @auto_docstring class SeamlessM4TPreTrainedModel(PreTrainedModel):     config: SeamlessM4TConfig  ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TScaledWordEmbedding`

Occurrences: 4

Context: ...caledWordEmbedding with M2M100->SeamlessM4T class SeamlessM4TScaledWordEmbedding(nn.Embedding):     """     This module overrides ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TSinusoidalPositionalEmbedding`

Occurrences: 3

Context: ...m2m_100.M2M100SinusoidalPositionalEmbedding class SeamlessM4TSinusoidalPositionalEmbedding(nn.Module):     """This module produces sinusoida...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TSpeechEncoder`

Occurrences: 5

Context: ...amlessM4TConformerEncoderLayer`].     """ ) class SeamlessM4TSpeechEncoder(SeamlessM4TPreTrainedModel):     main_input_name ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TTextToUnitForConditionalGeneration`

Occurrences: 7

Context: ...l is a [`SeamlessM4TTextToUnit`].     """ ) class SeamlessM4TTextToUnitForConditionalGeneration(SeamlessM4TPreTrainedModel, GenerationMixin):    ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TTextToUnitModel`

Occurrences: 3

Context: ...oder is a [`SeamlessM4TDecoder`].     """ ) class SeamlessM4TTextToUnitModel(SeamlessM4TPreTrainedModel):     def __init__(   ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `SeamlessM4TVariancePredictor`

Occurrences: 2

Context: ...s + residual         return hidden_states   class SeamlessM4TVariancePredictor(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `StoppingCriteriaList`

Occurrences: 2

Context: ...r advanced users.             stopping_criteria (`StoppingCriteriaList`, *optional*):                 Custom stopping cr...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `Tensor`

Occurrences: 85

Context: ...t Optional, Union  import torch from torch import Tensor, nn from torch.nn import CrossEntropyLoss  from ....

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `ValueError`

Occurrences: 30

Context: ...en_id      if pad_token_id is None:         raise ValueError("self.model.config.pad_token_id has to be defined...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `__init__`

Occurrences: 66

Context: ...formerPositionalConvEmbedding(nn.Module):     def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `_apply_relative_embeddings`

Occurrences: 3

Context: ...ce.co/papers/1901.02860             scores = self._apply_relative_embeddings(                 query=query, key=key, relative_p...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `_apply_rotary_embedding`

Occurrences: 3

Context: ...            )             query_key_states = self._apply_rotary_embedding(query_key_states, relative_position_embeddings)  ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `_compute_new_attention_mask`

Occurrences: 10

Context: ...pad_token_id)      return shifted_input_ids   def _compute_new_attention_mask(hidden_states: torch.Tensor, seq_lens: torch.Tens...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `_compute_sub_sample_lengths_from_attention_mask`

Occurrences: 8

Context: ...(config, act_fn="relu", dropout=dropout)      def _compute_sub_sample_lengths_from_attention_mask(self, attention_mask):         pad = self.kernel_...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `_conv_out_length`

Occurrences: 5

Context: ...gan convolutional layers         """          def _conv_out_length(input_length, kernel_size, stride, pad, dilation=...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `_get_dur_output_lengths`

Occurrences: 2

Context: ...inal processing         self.post_init()      def _get_dur_output_lengths(self, input_ids, dur_out):         """         Co...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `_get_output_hifigan_lengths`

Occurrences: 2

Context: ...).squeeze()          return unit_lengths      def _get_output_hifigan_lengths(self, input_lengths: Union[torch.LongTensor, int]...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...ormerEncoderLayer"]      @torch.no_grad()     def _init_weights(self, module: nn.Module):         """Initialize t...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `_transpose_conv_out_length`

Occurrences: 2

Context: ...ding_mode="floor") + 1             )          def _transpose_conv_out_length(input_length, kernel_size, stride, pad, dilation=...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `act_fn`

Occurrences: 9

Context: ...orward(nn.Module):     def __init__(self, config, act_fn=None, dropout=None):         super().__init__()  ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `activation_dropout`

Occurrences: 3

Context: ...en_size)         self.dropout = nn.Dropout(config.activation_dropout)         self.act = ACT2FN[config.activation_func...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `activation_fn`

Occurrences: 1

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `activation_function`

Occurrences: 5

Context: ...ivation_dropout)         self.act = ACT2FN[config.activation_function]      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `adaptor_dropout`

Occurrences: 1

Context: ...dim = config.hidden_size         dropout = config.adaptor_dropout          self.kernel_size = config.adaptor_kernel...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `adaptor_kernel_size`

Occurrences: 2

Context: ...daptor_dropout          self.kernel_size = config.adaptor_kernel_size         self.stride = config.adaptor_stride      ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `adaptor_stride`

Occurrences: 2

Context: ....adaptor_kernel_size         self.stride = config.adaptor_stride          # 1. residual convolution         self.r...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `add_adapter`

Occurrences: 1

Context: ...r = SeamlessM4TConformerAdapter(config) if config.add_adapter else None         self.inner_layer_norm = nn.Laye...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `all_hidden_states`

Occurrences: 12

Context: ...s=False,         return_dict=True,     ):         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          conv...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `apply_weight_norm`

Occurrences: 3

Context: ...(kernel_size * dilation - dilation) // 2      def apply_weight_norm(self):         weight_norm = nn.utils.weight_norm...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `arguments`

Occurrences: 26

Context: ...s:         kwargs (`dict`)`:              Keyword arguments are of two types:                  - Without a pr...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...EncoderLayer.__init__ with Wav2Vec2->SeamlessM4T, attention_dropout->speech_encoder_dropout, torch.nn->nn     def __i...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `attention_mask`

Occurrences: 139

Context: ...er_dropout)      def forward(self, hidden_states, attention_mask=None):         hidden_states = self.layer_norm(hi...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `attn_dropout`

Occurrences: 5

Context: ...=config.attention_dropout,         )         self.attn_dropout = nn.Dropout(config.dropout)         self.self_at...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `attn_output`

Occurrences: 14

Context: ... p=self.dropout, training=self.training)          attn_output = torch.bmm(attn_probs, value_states)          if...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `attn_probs`

Occurrences: 2

Context: ...            attn_weights_reshaped = None          attn_probs = nn.functional.dropout(attn_weights, p=self.drop...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `attn_weights`

Occurrences: 17

Context: ...r         # encoder layer.         hidden_states, attn_weights = self.self_attn(             hidden_states,     ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 4

Context: ...nd have to be reused in the following             attn_weights_reshaped = attn_weights.view(bsz, self.num_heads, tgt_len,...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `attn_weigts`

Occurrences: 2

Context: ..._layer_norm(hidden_states)         hidden_states, attn_weigts = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `auto_docstring`

Occurrences: 21

Context: ...PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from .configuration_seamless_m4t import ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...eTrainedModel):     config: SeamlessM4TConfig     base_model_prefix = "seamless_m4t"     supports_gradient_checkpoint...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `batch_first`

Occurrences: 1

Context: ...states = nn.utils.rnn.pad_sequence(hidden_states, batch_first=True).transpose(1, 2)          spkr = spkr.repeat...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `batch_id`

Occurrences: 4

Context: ...d. This function takes 2 arguments: the batch ID `batch_id` and                 `input_ids`. It has to retur...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `batch_norm`

Occurrences: 2

Context: ...e,             bias=False,         )         self.batch_norm = nn.BatchNorm1d(config.hidden_size)         self...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `batch_size`

Occurrences: 71

Context: ...   input_features (`torch.FloatTensor` of shape `(batch_size, sequence_length, num_banks)`):         Input aud...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `beam_indices`

Occurrences: 16

Context: ...idden_states: tuple[tuple[torch.Tensor]],         beam_indices: Optional[torch.Tensor] = None,     ) -> torch.Te...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `beam_indices_mask`

Occurrences: 5

Context: .... cut beam_indices to longest beam length         beam_indices_mask = beam_indices < 0         max_beam_length = (1 -...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `bool_mask`

Occurrences: 2

Context: ...vice=seq_lens.device).expand(batch_size, -1)      bool_mask = indices >= seq_lens.unsqueeze(1).expand(-1, mas...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ..."         # update config - used principality for bos_token_id etc.         config = copy.deepcopy(config)      ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `cache`

Occurrences: 2

Context: ...can subsequently re-use all key/value_states from cache                     curr_past_key_values = past_k...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `cache_position`

Occurrences: 22

Context: ...         output_attentions: bool = False,         cache_position: Optional[torch.Tensor] = None,     ) -> tuple[to...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `cached_rotary_positional_embedding`

Occurrences: 5

Context: ...  self.cached_sequence_length = None         self.cached_rotary_positional_embedding = None      def forward(self, hidden_states):    ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `cached_sequence_length`

Occurrences: 3

Context: ...egister_buffer("inv_freq", inv_freq)         self.cached_sequence_length = None         self.cached_rotary_positional_embe...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `compute_last_hidden_states_per_sample`

Occurrences: 1

Context: ...de) + 1          return seq_lens.floor()      def compute_last_hidden_states_per_sample(         self,         hidden_states: tuple[tuple...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `conv_attention_mask`

Occurrences: 5

Context: ...         output_attentions: bool = False,         conv_attention_mask: Optional[torch.Tensor] = None,     ):         # ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `conv_depthwise_kernel_size`

Occurrences: 3

Context: ...g):         super().__init__()         if (config.conv_depthwise_kernel_size - 1) % 2 == 1:             raise ValueError("`con...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `conv_module`

Occurrences: 2

Context: ...ig)          # Conformer Convolution         self.conv_module = SeamlessM4TConformerConvolutionModule(config)  ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `conv_post`

Occurrences: 5

Context: ...dilation, config.leaky_relu_slope))          self.conv_post = nn.Conv1d(channels, 1, kernel_size=7, stride=1,...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `conv_pre`

Occurrences: 5

Context: ...samples = len(config.upsample_rates)         self.conv_pre = nn.Conv1d(             model_in_dim,           ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `cos_embeddings`

Occurrences: 2

Context: ...ings = torch.cat((freqs, freqs), dim=-1)          cos_embeddings = embeddings.cos()[:, None, None, :]         sin_...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 3

Context: ...ns remain padded.             position_ids = self.create_position_ids_from_input_ids(                 input_ids, self.padding_idx, pas...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 2

Context: ...mbeds.size()[:-1]             position_ids = self.create_position_ids_from_inputs_embeds(                 inputs_embeds, past_key_values_l...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `cross_attention`

Occurrences: 2

Context: ..._norm = nn.LayerNorm(self.embed_dim)         self.cross_attention = SeamlessM4TAttention(             self.embed_di...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `cross_attention_layer_norm`

Occurrences: 2

Context: ...      layer_idx=layer_idx,         )         self.cross_attention_layer_norm = nn.LayerNorm(self.embed_dim)          self.ffn ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `cross_attentions`

Occurrences: 16

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_states = curr_past_key_values.lay...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ...n_states          # Cross-Attention Block         cross_attn_weights = None         if encoder_hidden_states is not No...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `cumulative_dur_out`

Occurrences: 2

Context: ...p(unit_lengths, 0, dur_out.shape[1] - 1)          cumulative_dur_out = torch.cumsum(dur_out, dim=1)         unit_lengt...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...l key/value_states from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `current_modality`

Occurrences: 10

Context: ...ed.weight",     }      def __init__(self, config, current_modality="text"):         r"""         current_modality (`...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = encoder_hidden_states if is_cross_attention els...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `custom_args`

Occurrences: 6

Context: ...decoder.embed_tokens = value      @auto_docstring(custom_args=SEAMLESS_M4T_COMMON_CUSTOM_ARGS)     def forward(...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `custom_intro`

Occurrences: 12

Context: ...kup matrix. """   @dataclass @auto_docstring(     custom_intro="""     Class defining the generated outputs from...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `d_model`

Occurrences: 6

Context: ...ax_len = config.max_source_positions         self.d_model = config.hidden_size         self.pe = None      ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...  import copy import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...amlessM4T model."""  import copy import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `dec_attn`

Occurrences: 6

Context: ...ts of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(         ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `dec_features`

Occurrences: 6

Context: ...        )          # decoder outputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         d...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `dec_hidden`

Occurrences: 6

Context: ...tputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `decoder_attention_heads`

Occurrences: 9

Context: ... config: SeamlessM4TConfig, decoder_ffn_dim=None, decoder_attention_heads=None, layer_idx=None):         super().__init__()...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `decoder_attention_mask`

Occurrences: 16

Context: ...r denoising pre-training following the paper.     decoder_attention_mask (`torch.LongTensor` of shape `(batch_size, target...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `decoder_attentions`

Occurrences: 8

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 8

Context: ...    def __init__(self, config: SeamlessM4TConfig, decoder_ffn_dim=None, decoder_attention_heads=None, layer_idx=Non...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `decoder_hidden_states`

Occurrences: 8

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `decoder_input_ids`

Occurrences: 66

Context: ...ssM4TFeatureExtractor.__call__`] for details.     decoder_input_ids (`torch.LongTensor` of shape `(batch_size, target...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 23

Context: ...or("You cannot specify both decoder_input_ids and decoder_inputs_embeds at the same time")         elif input_ids is not ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states is not None) else None          for idx, decoder_layer in enumerate(self.layers):             # add Laye...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `decoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.decoder_layerdrop         self.padding_idx = config.pad_token_id   ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ..."""     Transformer decoder consisting of *config.decoder_layers* layers. Each layer is a [`SeamlessM4TDecoderLaye...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `decoder_outputs`

Occurrences: 42

Context: ...s, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `decoder_start_token_id`

Occurrences: 7

Context: ...right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     Shift input ids one token to t...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `deepspeed`

Occurrences: 6

Context: ...ation import GenerationMixin from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...integra...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `depthwise_conv`

Occurrences: 2

Context: ...  )         self.glu = nn.GLU(dim=1)         self.depthwise_conv = nn.Conv1d(             config.hidden_size,     ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `div_term`

Occurrences: 5

Context: ..., dtype=torch.int64).float().unsqueeze(1)         div_term = torch.exp(             torch.arange(0, self.d_m...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ... generate(), e.g. `.generate(inputs, num_beams=4, do_sample=True)`.          For an overview of generation st...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `dropout_module`

Occurrences: 3

Context: ...  self.ln1 = nn.LayerNorm(embed_dim)         self.dropout_module = nn.Dropout(p=var_pred_dropout)         self.con...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `dropout_probability`

Occurrences: 6

Context: ...co/papers/1909.11556 for description)             dropout_probability = torch.rand([])              skip_the_layer = se...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `dur_out`

Occurrences: 7

Context: ...     def _get_dur_output_lengths(self, input_ids, dur_out):         """         Computes the output length ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `dur_predictor`

Occurrences: 2

Context: ...d_token_id = config.t2u_pad_token_id         self.dur_predictor = SeamlessM4TVariancePredictor(config)          s...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `emb_weights`

Occurrences: 4

Context: ... int, padding_idx: Optional[int] = None):         emb_weights = self.get_embedding(num_embeddings, embedding_di...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `embed_dim`

Occurrences: 56

Context: ...self, config):         super().__init__()         embed_dim = config.hidden_size         dropout = config.spe...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `embed_pos`

Occurrences: 2

Context: ...          if not self.is_t2u_encoder:             embed_pos = self.embed_positions(input)              hidden...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `embed_positions`

Occurrences: 9

Context: ...n_embeddings_type == "relative":             self.embed_positions = SeamlessM4TConformerRelPositionalEmbedding(conf...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `embed_scale`

Occurrences: 12

Context: ...dings: int, embedding_dim: int, padding_idx: int, embed_scale: Optional[float] = 1.0):         super().__init__...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `embed_tokens`

Occurrences: 42

Context: ... self,         config: SeamlessM4TConfig,         embed_tokens: Optional[nn.Embedding] = None,         is_t2u_en...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `embed_tokens_decoder`

Occurrences: 6

Context: ... self,         config: SeamlessM4TConfig,         embed_tokens_decoder: Optional[nn.Embedding] = None,     ):         r"...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `embedding_dim`

Occurrences: 13

Context: ... """      def __init__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed_scale: Optional[flo...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `encoder`

Occurrences: 21

Context: ...n is identical to a vanilla Transformer         # encoder layer.         hidden_states, attn_weights = self...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `encoder_attention_heads`

Occurrences: 8

Context: ... config: SeamlessM4TConfig, encoder_ffn_dim=None, encoder_attention_heads=None):         super().__init__()         encoder...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `encoder_attention_mask`

Occurrences: 31

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `encoder_attentions`

Occurrences: 8

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )   @auto_doc...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 8

Context: ...    def __init__(self, config: SeamlessM4TConfig, encoder_ffn_dim=None, encoder_attention_heads=None):         supe...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `encoder_hidden_states`

Occurrences: 44

Context: ...elf,         hidden_states: torch.Tensor,         encoder_hidden_states: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 8

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ... if output_attentions else None          for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.encoder_layerdrop         self.padding_idx = config.pad_token_id   ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* self attention layers. Each layer is a [`Seamles...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `encoder_outputs`

Occurrences: 117

Context: ... self.feature_projection(input_features)          encoder_outputs = self.encoder(             hidden_states,       ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ...ask(attention_mask, inputs_embeds.dtype)          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `end_idx`

Occurrences: 2

Context: ....size(1) // 2 - hidden_states.size(1) + 1         end_idx = self.pe.size(1) // 2 + hidden_states.size(1)   ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...ossary#decoder-input-ids)          Bart uses the `eos_token_id` as the starting token for `decoder_input_ids` ge...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `expanded_hidden_states`

Occurrences: 2

Context: ...      hidden_states = encoder_outputs[0]          expanded_hidden_states = self.intermediate_ffn(hidden_states)         hi...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `extend_pe`

Occurrences: 3

Context: ...g.hidden_size         self.pe = None         self.extend_pe(torch.tensor(0.0).expand(1, self.max_len))      d...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `fairseq`

Occurrences: 1

Context: ...ymbols         are ignored. This is modified from fairseq's `utils.make_positions`.          Args:         ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `feat_extract_activation`

Occurrences: 1

Context: ...onvEmbedding with Wav2Vec2->SeamlessM4TConformer, feat_extract_activation->speech_encoder_hidden_act class SeamlessM4TConfo...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `feature_dim`

Occurrences: 8

Context: ...head attention output.         # (batch, seq_len, feature_dim) -> (batch, feature_dim, seq_len)         residua...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...):         super().__init__(config)          self.feature_projection = SeamlessM4TConformerFeatureProjection(config)  ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `feature_projection_input_dim`

Occurrences: 2

Context: ..._()         self.layer_norm = nn.LayerNorm(config.feature_projection_input_dim, eps=config.layer_norm_eps)         self.projecti...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `ffn_dim`

Occurrences: 5

Context: ...    def __init__(self, config: SeamlessM4TConfig, ffn_dim: int):         super().__init__()         self.fc...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `ffn_dropout`

Occurrences: 4

Context: ...m = nn.LayerNorm(config.hidden_size)         self.ffn_dropout = nn.Dropout(config.activation_dropout)      def ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `ffn_layer_norm`

Occurrences: 6

Context: ...out(dropout)          # Feed-forward         self.ffn_layer_norm = nn.LayerNorm(embed_dim)         self.ffn = Seam...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...mlessM4TConformerFeedForward(config)         self.final_layer_norm = nn.LayerNorm(embed_dim)      def forward(      ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `format_speech_generation_kwargs`

Occurrences: 4

Context: ....masked_fill(bool_mask, 0)      return mask   def format_speech_generation_kwargs(kwargs):     """     Format kwargs for SeamlessM4...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `forward`

Occurrences: 48

Context: ...ACT2FN[config.speech_encoder_hidden_act]      def forward(self, hidden_states):         hidden_states = hid...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `from`

Occurrences: 54

Context: ...ch SeamlessM4T model."""  import copy import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `generate`

Occurrences: 57

Context: ..._length)`, *optional*):         Default behavior: generate a tensor that ignores pad tokens in `decoder_inpu...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `generate_config`

Occurrences: 2

Context: ...nal*):                 Ad hoc parametrization of `generate_config` and/or additional model-specific kwargs that wil...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `generate_speech`

Occurrences: 8

Context: ...None,         spkr_id: Optional[int] = 0,         generate_speech: Optional[bool] = True,         **kwargs,     ) -...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `generated_length`

Occurrences: 1

Context: ...e*num_beams*num_return_sequences,                 generated_length, hidden_size).             beam_indices (`torch.L...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `generation_config`

Occurrences: 40

Context: ...  kwargs_speech[key] = value         elif key == "generation_config":             kwargs_text[key] = value         el...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `generation_steps`

Occurrences: 1

Context: ...e: (batch_size*vocab_size*num_return_sequences, # generation_steps, hidden_dim)         last_hidden_states = torch.c...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `generation_strategies`

Occurrences: 5

Context: ...amples, check out the [following         guide](./generation_strategies).          </Tip>          Parameters:           ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `get_decoder`

Occurrences: 5

Context: ...self):         return self.model.encoder      def get_decoder(self):         return self.model.decoder      def...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `get_default_dtype`

Occurrences: 1

Context: ...[padding_idx, :] = 0          return emb.to(torch.get_default_dtype())      @torch.no_grad()     def forward(        ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `get_embedding`

Occurrences: 2

Context: ...Optional[int] = None):         emb_weights = self.get_embedding(num_embeddings, embedding_dim, padding_idx)      ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `get_encoder`

Occurrences: 6

Context: ...inal processing         self.post_init()      def get_encoder(self):         return self.model.encoder      def...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `get_input_embeddings`

Occurrences: 6

Context: ...self):         return self.model.decoder      def get_input_embeddings(self):         return self.model.decoder.embed_to...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...s_m4t import SeamlessM4TConfig   logger = logging.get_logger(__name__)  SEAMLESS_M4T_COMMON_CUSTOM_ARGS = r"""...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `get_padding`

Occurrences: 3

Context: ...ion=dilation[i],                     padding=self.get_padding(kernel_size, dilation[i]),                 )     ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         a...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `gradient_checkpointing`

Occurrences: 4

Context: ...en_size, eps=config.layer_norm_eps)          self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `half_dim`

Occurrences: 3

Context: ... "Attention Is All You Need".         """         half_dim = embedding_dim // 2         emb = math.log(10000...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `head_dim`

Occurrences: 10

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         self.config = co...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `head_size`

Occurrences: 14

Context: ...s=True):         super().__init__()          self.head_size = config.hidden_size // config.speech_encoder_att...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `hidden_dim`

Occurrences: 1

Context: ...ab_size*num_return_sequences, # generation_steps, hidden_dim)         last_hidden_states = torch.concat([hidde...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `hidden_size`

Occurrences: 62

Context: ...oatTensor` of shape`(batch_size, sequence_length, hidden_size)`, *optional*):         Optionally, instead of pa...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `hidden_state`

Occurrences: 3

Context: ...rom the config (stored in the class) rather than `hidden_state` because `attn_output` can be         # partition...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `hidden_states`

Occurrences: 378

Context: ...ifted_input_ids   def _compute_new_attention_mask(hidden_states: torch.Tensor, seq_lens: torch.Tensor):     """  ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `hidden_states.`

Occurrences: 35

Context: ... seq_len)`     """     batch_size, mask_seq_len = hidden_states.shape[:2]      indices = torch.arange(mask_seq_len...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `hifi_gan`

Occurrences: 10

Context: ...r_num_langs, config.lang_embed_dim)          self.hifi_gan = SeamlessM4THifiGan(config)          # Initializ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `https`

Occurrences: 15

Context: ...odify to your needs. See diagram 1 in [the paper](https://huggingface.co/papers/1910.13461) for more     ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `idx_most_probable_sequences_per_batch`

Occurrences: 18

Context: ...         if num_return_sequences > 1:             idx_most_probable_sequences_per_batch = text_generation_output.sequences_scores.view(ba...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `in_channels`

Occurrences: 2

Context: ...qrt(1 / (module.conv.kernel_size[0] * module.conv.in_channels)),             )             init.constant_(modul...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...:             k = math.sqrt(1 / module.projection.in_features)             init.uniform_(module.projection.weig...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `incremental_indices`

Occurrences: 2

Context: ...   mask = input_ids.ne(padding_idx).int()         incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `index_select`

Occurrences: 1

Context: ...m, self.padding_idx)          return self.weights.index_select(0, position_ids.view(-1)).view(bsz, seq_len, self...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...torch.nn import CrossEntropyLoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...itialize the weights"""         std = self.config.initializer_range         if isinstance(module, nn.Linear):        ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `inner_layer_norm`

Occurrences: 2

Context: ...fig) if config.add_adapter else None         self.inner_layer_norm = nn.LayerNorm(config.hidden_size)          # Ini...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `input_embeds`

Occurrences: 4

Context: ...ze=7, stride=1, padding=3)      def forward(self, input_embeds: torch.FloatTensor) -> torch.FloatTensor:        ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `input_features`

Occurrences: 58

Context: ...me__)  SEAMLESS_M4T_COMMON_CUSTOM_ARGS = r"""     input_features (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `input_ids`

Occurrences: 111

Context: ...he model will create this tensor by shifting the `input_ids` to the right         for denoising pre-training ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `input_len`

Occurrences: 1

Context: ... parts             # the length of self.pe is 2 * input_len - 1             if self.pe.size(1) >= x.size(1) *...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `input_length`

Occurrences: 4

Context: ... layers         """          def _conv_out_length(input_length, kernel_size, stride, pad, dilation=1):          ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `input_lengths`

Occurrences: 12

Context: ...engths      def _get_output_hifigan_lengths(self, input_lengths: Union[torch.LongTensor, int]):         """      ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `input_modalities`

Occurrences: 5

Context: ...odel):     main_input_name = "input_features"     input_modalities = "audio"      def __init__(self, config: Seamles...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `input_shape`

Occurrences: 10

Context: ...        Returns: torch.Tensor         """         input_shape = inputs_embeds.size()[:-1]         sequence_leng...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `inputs_embeds`

Occurrences: 78

Context: ...         information on the default strategy.     inputs_embeds (`torch.FloatTensor` of shape`(batch_size, sequen...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `inputs_ids`

Occurrences: 2

Context: ...D `batch_id` and the previously generated tokens `inputs_ids`. This argument is useful                 for con...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `intermediate_act_fn`

Occurrences: 2

Context: ...ig.speech_encoder_intermediate_size)         self.intermediate_act_fn = ACT2FN[act_fn] if isinstance(act_fn, str) else ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `intermediate_dense`

Occurrences: 2

Context: ...ediate_dropout = nn.Dropout(dropout)         self.intermediate_dense = nn.Linear(config.hidden_size, config.speech_enc...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `intermediate_dropout`

Occurrences: 2

Context: ...se config.speech_encoder_hidden_act          self.intermediate_dropout = nn.Dropout(dropout)         self.intermediate_d...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `intermediate_ffn`

Occurrences: 2

Context: ... SeamlessM4TConformerEncoder(config)         self.intermediate_ffn = SeamlessM4TConformerFeedForward(config, act_fn=...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `inv_freq`

Occurrences: 6

Context: ...     base = config.rotary_embedding_base          inv_freq = 1.0 / (base ** (torch.arange(0, dim, 2, dtype=t...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ... bool = False,         bias: bool = True,         is_causal: bool = False,         config: Optional[SeamlessM...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ...attention layer         # for the decoder         is_cross_attention = encoder_hidden_states is not None          bsz,...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `is_decoder`

Occurrences: 6

Context: ...heads: int,         dropout: float = 0.0,         is_decoder: bool = False,         bias: bool = True,        ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 3

Context: ...rationMixin from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `is_fsdp_managed_module`

Occurrences: 2

Context: ...ed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_module from ...modeling_attn_mask_utils import (     _pr...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...elf.q_proj(hidden_states) * self.scaling          is_updated = False         if past_key_values is not None:  ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...creating this class."             )          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv1d):             init.kaiming_normal_(module.weight)             if module.bias is not ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `kernel_size`

Occurrences: 46

Context: ...size,             config.hidden_size,             kernel_size=config.num_conv_pos_embeddings,             paddi...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `key_states`

Occurrences: 10

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `kwargs_speech`

Occurrences: 26

Context: ...tribute kwargs to models     kwargs_text = {}     kwargs_speech = {}     for key, value in kwargs.items():       ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `kwargs_text`

Occurrences: 31

Context: ...her.     """     # attribute kwargs to models     kwargs_text = {}     kwargs_speech = {}     for key, value in...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `lang_code_to_id`

Occurrences: 12

Context: ..._id", "vocoder_lang_code_to_id"]:                 lang_code_to_id = getattr(self.generation_config, key, None)     ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `lang_embed_dim`

Occurrences: 3

Context: ...    model_in_dim = config.unit_embed_dim + config.lang_embed_dim + config.spkr_embed_dim         self.leaky_relu_s...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `lang_id`

Occurrences: 5

Context: ...put_ids: torch.LongTensor, spkr_id: torch.Tensor, lang_id: torch.Tensor     ) -> tuple[torch.Tensor]:      ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `language_embedding`

Occurrences: 2

Context: ...er_num_spkrs, config.spkr_embed_dim)         self.language_embedding = nn.Embedding(config.vocoder_num_langs, config.l...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `last_hidden_state`

Occurrences: 26

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `last_hidden_states`

Occurrences: 10

Context: ...         ```"""         # 1. First, let's compute last_hidden_states from hidden_states.         # For each generation...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `layer_idx`

Occurrences: 17

Context: ...nfig: Optional[SeamlessM4TConfig] = None,         layer_idx: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `layer_norm`

Occurrences: 10

Context: ... config):         super().__init__()         self.layer_norm = nn.LayerNorm(config.feature_projection_input_di...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `layer_norm_eps`

Occurrences: 2

Context: ...m(config.feature_projection_input_dim, eps=config.layer_norm_eps)         self.projection = nn.Linear(config.featu...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `layer_outputs`

Occurrences: 12

Context: ...d zero3 all gpus must run in sync                 layer_outputs = layer(                     hidden_states,      ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `leaky_relu`

Occurrences: 4

Context: ..._states             hidden_states = nn.functional.leaky_relu(hidden_states, self.leaky_relu_slope)            ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `leaky_relu_slope`

Occurrences: 9

Context: ...elf, channels, kernel_size=3, dilation=(1, 3, 5), leaky_relu_slope=0.1):         super().__init__()         self.lea...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `linear_k`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.linear_k = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `linear_out`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.linear_out = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `linear_pos`

Occurrences: 2

Context: ...ormation for positional encoding             self.linear_pos = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `linear_q`

Occurrences: 2

Context: ...f use_position_embeddings else None          self.linear_q = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `linear_v`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.linear_v = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `lm_head`

Occurrences: 18

Context: ... "text_decoder",     ]     _tied_weights_keys = {"lm_head.weight": "model.decoder.embed_tokens.weight"}    ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `lm_logits`

Occurrences: 30

Context: ... cache_position=cache_position,         )         lm_logits = self.lm_head(outputs[0])          masked_lm_los...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `log_dur_pred`

Occurrences: 2

Context: ...guage_embedding(lang_id).transpose(1, 2)          log_dur_pred = self.dur_predictor(hidden_states.transpose(1, 2...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `logits_processor`

Occurrences: 6

Context: ...ang=None,         generation_config=None,         logits_processor=None,         stopping_criteria=None,         pre...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `loss_fct`

Occurrences: 12

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             labels = labels....

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `main_input_name`

Occurrences: 9

Context: ...M4TSpeechEncoder(SeamlessM4TPreTrainedModel):     main_input_name = "input_features"     input_modalities = "audio"...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `make_positions`

Occurrences: 1

Context: ...e ignored. This is modified from fairseq's `utils.make_positions`.          Args:             x: torch.Tensor x:  ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `make_weights`

Occurrences: 3

Context: ...      self.padding_idx = padding_idx         self.make_weights(num_positions + self.offset, embedding_dim, paddi...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `mask_seq_len`

Occurrences: 4

Context: ... shape `(batch, seq_len)`     """     batch_size, mask_seq_len = hidden_states.shape[:2]      indices = torch.ar...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `masked_fill`

Occurrences: 3

Context: ...ones((batch_size, mask_seq_len))      mask = mask.masked_fill(bool_mask, 0)      return mask   def format_speec...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...in labels by `pad_token_id`     shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)      ret...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `masked_lm_loss`

Occurrences: 30

Context: ...    lm_logits = self.lm_head(outputs[0])          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `math`

Occurrences: 10

Context: ...PyTorch SeamlessM4T model."""  import copy import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `max_beam_length`

Occurrences: 3

Context: ...     beam_indices_mask = beam_indices < 0         max_beam_length = (1 - beam_indices_mask.long()).sum(-1).max()   ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `max_len`

Occurrences: 2

Context: ... config):         super().__init__()         self.max_len = config.max_source_positions         self.d_mode...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...d dimension (sequence_length) is either equal to `max_length` or shorter if all batches finished         early...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `max_pos`

Occurrences: 3

Context: ... )          # expand embeddings if needed         max_pos = self.padding_idx + 1 + seq_len + past_key_value...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...ncoder         self.max_source_positions = config.max_position_embeddings          if not self.is_t2u_encoder:             ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `max_source_positions`

Occurrences: 3

Context: ... super().__init__()         self.max_len = config.max_source_positions         self.d_model = config.hidden_size        ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `max_target_positions`

Occurrences: 2

Context: ... self.vocab_size = config.vocab_size         self.max_target_positions = config.max_position_embeddings         embed_sc...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `model_in_dim`

Occurrences: 5

Context: ...essM4TConfig):         super().__init__()         model_in_dim = config.unit_embed_dim + config.lang_embed_dim +...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...ations.fsdp import is_fsdp_managed_module from ...modeling_attn_mask_utils import (     _prepare_4d_attention_mask,     _pre...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `modeling_bart`

Occurrences: 3

Context: ...ant to change padding behavior, you should read [`modeling_bart._prepare_decoder_attention_mask`]         and mod...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...     _prepare_4d_causal_attention_mask, ) from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `modeling_nllb_moe`

Occurrences: 1

Context: ...aped   # Copied from transformers.models.nllb_moe.modeling_nllb_moe.NllbMoeDenseActDense with NllbMoe->SeamlessM4T,De...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `modeling_roberta`

Occurrences: 1

Context: ...hod     # Copied from transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...delOutput,     Wav2Vec2BaseModelOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import Model...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `modifier_rank`

Occurrences: 1

Context: ...epspeed.zero.GatheredParameters(self.conv.weight, modifier_rank=0):                 self.conv = weight_norm(self....

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `new_last_hidden_states`

Occurrences: 1

Context: ...candidate for each beam         # in other words, new_last_hidden_states[i,j,k] = last_hidden_states[beam_indices[i,j,k], ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...xpand(-1, mask_seq_len)      mask = hidden_states.new_ones((batch_size, mask_seq_len))      mask = mask.mask...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ... right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifted_input_ids[:, 1:] = i...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `nllb_moe`

Occurrences: 1

Context: ...ghts_reshaped   # Copied from transformers.models.nllb_moe.modeling_nllb_moe.NllbMoeDenseActDense with NllbM...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...urn emb.to(torch.get_default_dtype())      @torch.no_grad()     def forward(         self,         input_id...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `norm_hidden_states`

Occurrences: 2

Context: ...hidden states are needed for quantization         norm_hidden_states = self.layer_norm(hidden_states)         hidden_s...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `num_adapter_layers`

Occurrences: 1

Context: ...nformerAdapterLayer(config) for _ in range(config.num_adapter_layers))      def forward(self, hidden_states, attention...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...ryPositionalEmbedding with Wav2Vec2->SeamlessM4T, num_attention_heads->speech_encoder_attention_heads class SeamlessM4T...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `num_banks`

Occurrences: 4

Context: ...atTensor` of shape `(batch_size, sequence_length, num_banks)`):         Input audio features. This should be ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `num_beams`

Occurrences: 7

Context: ...ecoder) of torch.FloatTensor of shape (batch_size*num_beams*num_return_sequences,                 generated_l...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 1

Context: ...nv_pos_embeddings // 2,             groups=config.num_conv_pos_embedding_groups,         )          weight_norm = nn.utils.weight...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 5

Context: ...onfig.hidden_size,             kernel_size=config.num_conv_pos_embeddings,             padding=config.num_conv_pos_embeddin...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `num_embeddings`

Occurrences: 9

Context: ...embeddings scale.     """      def __init__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `num_frames`

Occurrences: 2

Context: ...tched, will be of             shape `(batch_size, num_frames,)`. If un-batched, will be of shape `(num_frames,...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `num_heads`

Occurrences: 33

Context: ...onfig.speech_encoder_attention_heads         self.num_heads = config.speech_encoder_attention_heads         s...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `num_kernels`

Occurrences: 5

Context: ...relu_slope = config.leaky_relu_slope         self.num_kernels = len(config.resblock_kernel_sizes)         self....

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `num_pad_remove`

Occurrences: 3

Context: ...eddings):         super().__init__()         self.num_pad_remove = 1 if num_conv_pos_embeddings % 2 == 0 else 0   ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `num_positions`

Occurrences: 2

Context: ...eddings of any length."""      def __init__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[i...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `num_return_sequences`

Occurrences: 19

Context: ... torch.FloatTensor of shape (batch_size*num_beams*num_return_sequences,                 generated_length, hidden_size). ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `num_upsamples`

Occurrences: 2

Context: ... = len(config.resblock_kernel_sizes)         self.num_upsamples = len(config.upsample_rates)         self.conv_pr...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `output_attentions`

Occurrences: 110

Context: ...mbeddings: Optional[torch.Tensor] = None,         output_attentions: bool = False,     ) -> tuple[torch.Tensor, Optio...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `output_dense`

Occurrences: 2

Context: ...isinstance(act_fn, str) else act_fn          self.output_dense = nn.Linear(config.speech_encoder_intermediate_si...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `output_dropout`

Occurrences: 2

Context: ...termediate_size, config.hidden_size)         self.output_dropout = nn.Dropout(dropout)      def forward(self, hidd...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `output_hidden_states`

Occurrences: 90

Context: ...sk=None,         output_attentions=False,         output_hidden_states=False,         return_dict=True,     ):         a...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `output_modalities`

Occurrences: 3

Context: ...SeamlessM4TPreTrainedModel, GenerationMixin):     output_modalities = "audio"     _keys_to_ignore_on_load_missing = [...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `output_scores`

Occurrences: 3

Context: ...rn_dict_in_generate"] = True         kwargs_text["output_scores"] = True          text_decoder_input_ids = kwargs...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `output_unit_ids`

Occurrences: 6

Context: ...embeds=t2u_input_embeds, **kwargs_speech)         output_unit_ids = unit_ids.detach().clone()          # get rid of...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `pad_sequence`

Occurrences: 1

Context: ...      ]              hidden_states = nn.utils.rnn.pad_sequence(hidden_states, batch_first=True).transpose(1, 2) ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `pad_token_id`

Occurrences: 28

Context: ...t def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     S...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `padding_idx`

Occurrences: 32

Context: ...__(self, num_embeddings: int, embedding_dim: int, padding_idx: int, embed_scale: Optional[float] = 1.0):       ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `past_key_values`

Occurrences: 71

Context: ...ing token for `decoder_input_ids` generation. If `past_key_values`         is used, optionally only the last `decod...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `past_key_values_length`

Occurrences: 12

Context: ...ts_embeds: Optional[torch.Tensor] = None,         past_key_values_length: int = 0,     ):         if input_ids is not None...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `pe_negative`

Occurrences: 6

Context: ...ve = torch.zeros(x.size(1), self.d_model)         pe_negative = torch.zeros(x.size(1), self.d_model)         po...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `pe_positive`

Occurrences: 6

Context: ...ative relative positions otherwise (i<j).         pe_positive = torch.zeros(x.size(1), self.d_model)         pe...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `pos_bias_u`

Occurrences: 4

Context: ...co/papers/1901.02860 Section 3.3             self.pos_bias_u = nn.Parameter(torch.zeros(self.num_heads, self.h...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `pos_bias_v`

Occurrences: 4

Context: ...self.num_heads, self.head_size))             self.pos_bias_v = nn.Parameter(torch.zeros(self.num_heads, self.h...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `position_embeddings_type`

Occurrences: 9

Context: ...onfig.speech_encoder_attention_heads         self.position_embeddings_type = config.position_embeddings_type if use_position...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `position_ids`

Occurrences: 5

Context: ...ids. Any padded tokens remain padded.             position_ids = self.create_position_ids_from_input_ids(       ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `post_init`

Occurrences: 12

Context: ...e weights and apply final processing         self.post_init()      def forward(         self,         input_f...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `prefix_allowed_tokens_fn`

Occurrences: 6

Context: ...sor=None,         stopping_criteria=None,         prefix_allowed_tokens_fn=None,         synced_gpus=False,         **kwargs...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `prepare_decoder_input_ids_from_labels`

Occurrences: 1

Context: ...ns=outputs.encoder_attentions,         )      def prepare_decoder_input_ids_from_labels(self, labels: torch.Tensor):         return shift...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `proj_relative_position_embeddings`

Occurrences: 8

Context: ...       # => (batch, head, 2*time1-1, d_k)         proj_relative_position_embeddings = self.linear_pos(relative_position_embeddings)  ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `proj_shape`

Occurrences: 4

Context: ...values.is_updated[self.layer_idx] = True          proj_shape = (bsz * self.num_heads, -1, self.head_dim)      ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `q_with_bias_u`

Occurrences: 2

Context: ..._k)         query = query.transpose(1, 2)         q_with_bias_u = (query + self.pos_bias_u).transpose(1, 2)      ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `q_with_bias_v`

Occurrences: 2

Context: ...(query + self.pos_bias_u).transpose(1, 2)         q_with_bias_v = (query + self.pos_bias_v).transpose(1, 2)      ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `query_key_states`

Occurrences: 6

Context: ...e query/key states can be != value states         query_key_states = hidden_states         value_states = hidden_sta...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...n_states.size()          # get query proj         query_states = self.q_proj(hidden_states) * self.scaling      ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ..., dtype=torch.int64).float() / dim))         self.register_buffer("inv_freq", inv_freq)         self.cached_sequenc...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `register_external_parameter`

Occurrences: 2

Context: ...v = self.conv.weight_v             deepspeed.zero.register_external_parameter(self, weight_v)             deepspeed.zero.regist...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `relative_position_embeddings`

Occurrences: 24

Context: ...f.pe.size(1) // 2 + hidden_states.size(1)         relative_position_embeddings = self.pe[:, start_idx:end_idx]          return r...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `remove_weight_norm`

Occurrences: 8

Context: ...f.convs2:             weight_norm(layer)      def remove_weight_norm(self):         for layer in self.convs1:         ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `repeat_interleave`

Occurrences: 2

Context: ...s.size(0) == 1:             hidden_states = torch.repeat_interleave(hidden_states, dur_out.view(-1), dim=2)         e...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `res_state`

Occurrences: 3

Context: ...s = self.upsampler[i](hidden_states)              res_state = self.resblocks[i * self.num_kernels](hidden_sta...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `resblock_dilation_sizes`

Occurrences: 2

Context: ...ation in zip(config.resblock_kernel_sizes, config.resblock_dilation_sizes):                 self.resblocks.append(HifiGanRe...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `resblock_kernel_sizes`

Occurrences: 3

Context: ..._relu_slope         self.num_kernels = len(config.resblock_kernel_sizes)         self.num_upsamples = len(config.upsample...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `residual_conv`

Occurrences: 2

Context: ...layer_norm = nn.LayerNorm(embed_dim)         self.residual_conv = nn.Conv1d(             embed_dim,             2...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `residual_layer_norm`

Occurrences: 2

Context: ...e          # 1. residual convolution         self.residual_layer_norm = nn.LayerNorm(embed_dim)         self.residual_c...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `return_dict`

Occurrences: 95

Context: ...alse,         output_hidden_states=False,         return_dict=True,     ):         all_hidden_states = () if ou...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `return_dict_in_generate`

Occurrences: 7

Context: ...`torch.LongTensor`: A [`~utils.ModelOutput`] (if `return_dict_in_generate=True`             or when `config.return_dict_in_...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `return_intermediate_token_ids`

Occurrences: 15

Context: ...input_ids: Optional[torch.Tensor] = None,         return_intermediate_token_ids: Optional[bool] = None,         tgt_lang: Optiona...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `return_sequences`

Occurrences: 3

Context: ...  # take most probable hidden states per batch of return_sequences         # (batch_size*num_return_sequences, ...) ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `rotary_embedding_base`

Occurrences: 1

Context: ...ech_encoder_attention_heads         base = config.rotary_embedding_base          inv_freq = 1.0 / (base ** (torch.arange(...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `rotated_states`

Occurrences: 2

Context: ...hidden_states[..., self.head_size // 2 :]         rotated_states = torch.cat((-rotated_states_end, rotated_states_...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `rotated_states_begin`

Occurrences: 3

Context: ...en_states = hidden_states.transpose(0, 1)         rotated_states_begin = hidden_states[..., : self.head_size // 2]      ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `rotated_states_end`

Occurrences: 2

Context: ...hidden_states[..., : self.head_size // 2]         rotated_states_end = hidden_states[..., self.head_size // 2 :]      ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...* pad - dilation * (kernel_size - 1) - 1, stride, rounding_mode="floor") + 1             )          def _transpos...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `scale_embedding`

Occurrences: 2

Context: ...     embed_scale = math.sqrt(embed_dim) if config.scale_embedding else 1.0              self.embed_tokens = Seamles...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `scores_ac`

Occurrences: 2

Context: ...         # => (batch, head, time1, time2)         scores_ac = torch.matmul(q_with_bias_u, key.transpose(-2, -...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `scores_bd`

Occurrences: 14

Context: ...     # => (batch, head, time1, 2*time1-1)         scores_bd = torch.matmul(q_with_bias_v, proj_relative_posit...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `scores_bd_padded`

Occurrences: 4

Context: ...=scores_bd.device, dtype=scores_bd.dtype)         scores_bd_padded = torch.cat([zero_pad, scores_bd], dim=-1)       ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `scores_bd_padded_shape`

Occurrences: 2

Context: ... torch.cat([zero_pad, scores_bd], dim=-1)         scores_bd_padded_shape = scores_bd.size()[:2] + (scores_bd.shape[3] + 1,...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `self_attn`

Occurrences: 8

Context: ...f_attn_dropout = nn.Dropout(dropout)         self.self_attn = SeamlessM4TConformerSelfAttention(config)      ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `self_attn_conv`

Occurrences: 2

Context: ...layer_norm = nn.LayerNorm(embed_dim)         self.self_attn_conv = nn.Conv1d(             embed_dim,             2...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `self_attn_dropout`

Occurrences: 4

Context: ...layer_norm = nn.LayerNorm(embed_dim)         self.self_attn_dropout = nn.Dropout(dropout)         self.self_attn = Se...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 8

Context: ...rd(config)          # Self-Attention         self.self_attn_layer_norm = nn.LayerNorm(embed_dim)         self.self_attn_...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `seq_len`

Occurrences: 20

Context: ...  Computes an attention mask of the form `(batch, seq_len)` with an attention for each element in the batch...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `seq_lens`

Occurrences: 25

Context: ...e_new_attention_mask(hidden_states: torch.Tensor, seq_lens: torch.Tensor):     """     Computes an attention...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `sequence_length`

Occurrences: 39

Context: ...tures (`torch.FloatTensor` of shape `(batch_size, sequence_length, num_banks)`):         Input audio features. This...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `sequences_scores`

Occurrences: 3

Context: ...able_sequences_per_batch = text_generation_output.sequences_scores.view(batch_size, -1)             idx_most_probabl...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `set_input_embeddings`

Occurrences: 6

Context: ...  return self.model.decoder.embed_tokens      def set_input_embeddings(self, value):         self.model.decoder.embed_to...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `set_modality`

Occurrences: 5

Context: ...inal processing         self.post_init()      def set_modality(self, modality="text"):         if modality == "t...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `shift_tokens_right`

Occurrences: 9

Context: ...opied from transformers.models.bart.modeling_bart.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, p...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ...ift input ids one token to the right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifte...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `sin_embeddings`

Occurrences: 2

Context: ...ings = embeddings.cos()[:, None, None, :]         sin_embeddings = embeddings.sin()[:, None, None, :]         # Co...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `skip_the_layer`

Occurrences: 3

Context: ...dropout_probability = torch.rand([])              skip_the_layer = self.training and dropout_probability < self.co...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `speaker_embedding`

Occurrences: 2

Context: ...n_vocab_size, config.unit_embed_dim)         self.speaker_embedding = nn.Embedding(config.vocoder_num_spkrs, config.s...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `speech_do_sample`

Occurrences: 3

Context: ...ample, calling `.generate(input_ids, num_beams=4, speech_do_sample=True)` will successively perform         beam-sea...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `speech_encoder`

Occurrences: 16

Context: ...e_on_load_missing = [         "vocoder",         "speech_encoder",         "text_encoder",         "text_decoder",...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `speech_encoder_attention_heads`

Occurrences: 4

Context: ... with Wav2Vec2->SeamlessM4T, num_attention_heads->speech_encoder_attention_heads class SeamlessM4TConformerRotaryPositionalEmbeddi...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `speech_encoder_dropout`

Occurrences: 7

Context: ...en_size)         self.dropout = nn.Dropout(config.speech_encoder_dropout)      def forward(self, hidden_states):         #...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `speech_encoder_hidden_act`

Occurrences: 4

Context: ...2->SeamlessM4TConformer, feat_extract_activation->speech_encoder_hidden_act class SeamlessM4TConformerPositionalConvEmbedding...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `speech_encoder_intermediate_size`

Occurrences: 2

Context: ...iate_dense = nn.Linear(config.hidden_size, config.speech_encoder_intermediate_size)         self.intermediate_act_fn = ACT2FN[act_fn...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `speech_encoder_layerdrop`

Occurrences: 1

Context: ...lf.training and dropout_probability < self.config.speech_encoder_layerdrop             if not skip_the_layer or synced_gpus:...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `speech_encoder_layers`

Occurrences: 2

Context: ...nformerEncoderLayer(config) for _ in range(config.speech_encoder_layers)]         )          self.layer_norm = nn.LayerNo...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `spkr_embed_dim`

Occurrences: 3

Context: ...g.unit_embed_dim + config.lang_embed_dim + config.spkr_embed_dim         self.leaky_relu_slope = config.leaky_relu...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `spkr_id`

Occurrences: 21

Context: ...rward(         self, input_ids: torch.LongTensor, spkr_id: torch.Tensor, lang_id: torch.Tensor     ) -> tup...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `src_len`

Occurrences: 12

Context: ...ates = value_states.reshape(*proj_shape)          src_len = key_states.size(1)         attn_weights = torch...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `src_seq_len`

Occurrences: 2

Context: ...        # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepare_4d_attenti...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `start_idx`

Occurrences: 2

Context: ...r):         self.extend_pe(hidden_states)         start_idx = self.pe.size(1) // 2 - hidden_states.size(1) + ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `stopping_criteria`

Occurrences: 6

Context: ...nfig=None,         logits_processor=None,         stopping_criteria=None,         prefix_allowed_tokens_fn=None,     ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `sub_sampled_lengths`

Occurrences: 12

Context: ...       if attention_mask is not None:             sub_sampled_lengths = self._compute_sub_sample_lengths_from_attention...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...Config     base_model_prefix = "seamless_m4t"     supports_gradient_checkpointing = True     _no_split_modules = ["SeamlessM4TEncod...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `synced_gpus`

Occurrences: 8

Context: ...     relative_position_embeddings = None          synced_gpus = is_deepspeed_zero3_enabled() or is_fsdp_managed...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `target_sequence_length`

Occurrences: 2

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):         Indices of decoder input ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `text_decoder`

Occurrences: 33

Context: ...speech_encoder",         "text_encoder",         "text_decoder",     ]     _tied_weights_keys = {"lm_head.weight...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `text_decoder_input_ids`

Occurrences: 23

Context: ...oderDecoderOutput`]         """         # prepare text_decoder_input_ids         text_decoder_input_ids = kwargs.pop("deco...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `text_decoder_lang_to_code_id`

Occurrences: 16

Context: ...              if hasattr(self.generation_config, "text_decoder_lang_to_code_id"):                 # also accept __xxx__         ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `text_encoder`

Occurrences: 18

Context: ...    "vocoder",         "speech_encoder",         "text_encoder",         "text_decoder",     ]     _tied_weights...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `text_generation_output`

Occurrences: 13

Context: ...der_input_ids          # first generation         text_generation_output = super().generate(input_ids, **kwargs_text)     ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `text_tgt_lang_id`

Occurrences: 10

Context: ...s priority over decoder input ids                 text_tgt_lang_id = self.generation_config.text_decoder_lang_to_cod...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `text_to_units`

Occurrences: 1

Context: ... "You cannot pass input_ids to the encoder of the text_to_units model. Pass inputs_embeds instead."             )...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `tgt_lang`

Occurrences: 72

Context: ...ower than `config.vocoder_num_spkrs`.             tgt_lang (`str`, *optional*):                 The language...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `tgt_len`

Occurrences: 18

Context: ...= encoder_hidden_states is not None          bsz, tgt_len, _ = hidden_states.size()          # get query pr...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `tgt_seq_len`

Occurrences: 2

Context: ...ot None:             # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepa...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `time_stamps`

Occurrences: 2

Context: ...ted in the dtype of the inv_freq constant         time_stamps = torch.arange(sequence_length).type_as(self.inv_...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...deepcopy(config)         for param, val in config.to_dict().items():             if param.startswith("t2u_"...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `to_drop`

Occurrences: 3

Context: ...co/papers/1909.11556 for description)             to_drop = False             if self.training:            ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `torch`

Occurrences: 280

Context: ...aclass from typing import Optional, Union  import torch from torch import Tensor, nn from torch.nn import...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...n  import torch from torch import Tensor, nn from torch.nn import CrossEntropyLoss  from ... import initiali...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `transformers.models.bart.modeling_bart.BartAttention.__init__`

Occurrences: 1

Context: ...tion Is All You Need' paper"""      # Copied from transformers.models.bart.modeling_bart.BartAttention.__init__ with Bart->SeamlessM4T     def __init__(         ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `transformers.models.bart.modeling_bart.shift_tokens_right`

Occurrences: 1

Context: ...########## UTILS ################   # Copied from transformers.models.bart.modeling_bart.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, p...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `transformers.models.m2m_100.modeling_m2m_100.M2M100ScaledWordEmbedding`

Occurrences: 1

Context: ...ITS related code ################   # Copied from transformers.models.m2m_100.modeling_m2m_100.M2M100ScaledWordEmbedding with M2M100->SeamlessM4T class SeamlessM4TScaledW...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `transformers.models.m2m_100.modeling_m2m_100.M2M100SinusoidalPositionalEmbedding`

Occurrences: 1

Context: ...ard(input_ids) * self.embed_scale   # Copied from transformers.models.m2m_100.modeling_m2m_100.M2M100SinusoidalPositionalEmbedding class SeamlessM4TSinusoidalPositionalEmbedding(nn...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `transformers.models.nllb_moe.modeling_nllb_moe.NllbMoeDenseActDense`

Occurrences: 1

Context: ...ttn_output, attn_weights_reshaped   # Copied from transformers.models.nllb_moe.modeling_nllb_moe.NllbMoeDenseActDense with NllbMoe->SeamlessM4T,DenseActDense->FeedForw...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_ids`

Occurrences: 1

Context: ...alues_length      @staticmethod     # Copied from transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_ids     def create_position_ids_from_input_ids(input_...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `transformers.models.speecht5.modeling_speecht5.HifiGanResidualBlock`

Occurrences: 1

Context: ...DER related code ################   # Copied from transformers.models.speecht5.modeling_speecht5.HifiGanResidualBlock class HifiGanResidualBlock(nn.Module):     def __...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2PositionalConvEmbedding`

Occurrences: 1

Context: ...DER related code ################   # Copied from transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2PositionalConvEmbedding with Wav2Vec2->SeamlessM4TConformer, feat_extract...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `transformers.models.wav2vec2_conformer.modeling_wav2vec2_conformer.Wav2Vec2ConformerEncoderLayer.__init__`

Occurrences: 1

Context: ...gface.co/papers/2005.08100."""      # Copied from transformers.models.wav2vec2_conformer.modeling_wav2vec2_conformer.Wav2Vec2ConformerEncoderLayer.__init__ with Wav2Vec2->SeamlessM4T, attention_dropout->sp...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `transformers.models.wav2vec2_conformer.modeling_wav2vec2_conformer.Wav2Vec2ConformerRelPositionalEmbedding`

Occurrences: 1

Context: ...ached_rotary_positional_embedding   # Copied from transformers.models.wav2vec2_conformer.modeling_wav2vec2_conformer.Wav2Vec2ConformerRelPositionalEmbedding with Wav2Vec2->SeamlessM4T class SeamlessM4TConfo...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `transformers.models.wav2vec2_conformer.modeling_wav2vec2_conformer.Wav2Vec2ConformerRotaryPositionalEmbedding`

Occurrences: 1

Context: ..., 2)         return hidden_states   # Copied from transformers.models.wav2vec2_conformer.modeling_wav2vec2_conformer.Wav2Vec2ConformerRotaryPositionalEmbedding with Wav2Vec2->SeamlessM4T, num_attention_heads->...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `transformers.models.wav2vec2_conformer.modeling_wav2vec2_conformer.Wav2Vec2ConformerSamePadLayer`

Occurrences: 1

Context: ...turn relative_position_embeddings   # Copied from transformers.models.wav2vec2_conformer.modeling_wav2vec2_conformer.Wav2Vec2ConformerSamePadLayer with Wav2Vec2->SeamlessM4T class SeamlessM4TConfo...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `transformers.models.wav2vec2_conformer.modeling_wav2vec2_conformer.Wav2Vec2ConformerSelfAttention._apply_relative_embeddings`

Occurrences: 1

Context: ...          return hidden_states      # Copied from transformers.models.wav2vec2_conformer.modeling_wav2vec2_conformer.Wav2Vec2ConformerSelfAttention._apply_relative_embeddings     def _apply_relative_embeddings(self, query, k...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `transformers.models.wav2vec2_conformer.modeling_wav2vec2_conformer.Wav2Vec2ConformerSelfAttention._apply_rotary_embedding`

Occurrences: 1

Context: ...   return hidden_states, probs      # Copied from transformers.models.wav2vec2_conformer.modeling_wav2vec2_conformer.Wav2Vec2ConformerSelfAttention._apply_rotary_embedding     def _apply_rotary_embedding(self, hidden_stat...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `transformers.models.wav2vec2_conformer.modeling_wav2vec2_conformer.Wav2Vec2ConformerSelfAttention.forward`

Occurrences: 1

Context: ...lf.num_heads, self.head_size))      # Copied from transformers.models.wav2vec2_conformer.modeling_wav2vec2_conformer.Wav2Vec2ConformerSelfAttention.forward     def forward(         self,         hidden_sta...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `type_as`

Occurrences: 3

Context: ...      time_stamps = torch.arange(sequence_length).type_as(self.inv_freq)         freqs = torch.einsum("i,j-...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `unit_embed_dim`

Occurrences: 4

Context: ...   super().__init__()          embed_dim = config.unit_embed_dim         kernel_size = config.variance_predictor_k...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `unit_embedding`

Occurrences: 2

Context: ...eamlessM4TVariancePredictor(config)          self.unit_embedding = nn.Embedding(config.unit_hifi_gan_vocab_size, c...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `unit_hifi_gan_vocab_size`

Occurrences: 1

Context: ...        self.unit_embedding = nn.Embedding(config.unit_hifi_gan_vocab_size, config.unit_embed_dim)         self.speaker_embe...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `unit_ids`

Occurrences: 39

Context: ...der_input_ids         # second generation         unit_ids = self.t2u_model.generate(inputs_embeds=t2u_input...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `unit_lengths`

Occurrences: 8

Context: ...gth after the duration layer.         """         unit_lengths = (input_ids != self.pad_token_id).sum(1)        ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `unit_sequence_length`

Occurrences: 2

Context: ...uences (`torch.LongTensor` of shape `(batch_size, unit_sequence_length)`, *optional*):         The generated translated ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `unit_sequences`

Occurrences: 5

Context: ...shed         early due to the `eos_token_id`.     unit_sequences (`torch.LongTensor` of shape `(batch_size, unit_s...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `upsample_initial_channel`

Occurrences: 4

Context: ...v1d(             model_in_dim,             config.upsample_initial_channel,             kernel_size=7,             stride=1,...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `upsample_kernel_sizes`

Occurrences: 2

Context: ...e) in enumerate(zip(config.upsample_rates, config.upsample_kernel_sizes)):             self.upsampler.append(            ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `upsample_rate`

Occurrences: 6

Context: ... self.upsampler = nn.ModuleList()         for i, (upsample_rate, kernel_size) in enumerate(zip(config.upsample_ra...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `upsample_rates`

Occurrences: 4

Context: ...el_sizes)         self.num_upsamples = len(config.upsample_rates)         self.conv_pre = nn.Conv1d(             m...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `use_cache`

Occurrences: 76

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = True,         cache_position: O...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `use_position_embeddings`

Occurrences: 3

Context: ...beddings.     """      def __init__(self, config, use_position_embeddings=True):         super().__init__()          self.h...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `use_return_dict`

Occurrences: 10

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_features is None:             r...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `value_states`

Occurrences: 14

Context: ...         query_key_states = hidden_states         value_states = hidden_states          if self.position_embeddi...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `var_pred_dropout`

Occurrences: 3

Context: ...e = config.variance_predictor_kernel_size         var_pred_dropout = config.var_pred_dropout          self.conv1 = n...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `variance_predictor_kernel_size`

Occurrences: 1

Context: ...onfig.unit_embed_dim         kernel_size = config.variance_predictor_kernel_size         var_pred_dropout = config.var_pred_dropou...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `view_as`

Occurrences: 1

Context: ...e)         scores_bd = scores_bd_padded[:, :, 1:].view_as(scores_bd)         scores_bd = scores_bd[:, :, :,...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `vocab_size`

Occurrences: 33

Context: ...from the last layer.         # shape: (batch_size*vocab_size*num_return_sequences, # generation_steps, hidden_...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `vocoder_lang_code_to_id`

Occurrences: 6

Context: ...decoder_lang_to_code_id", "t2u_lang_code_to_id", "vocoder_lang_code_to_id"]:                 lang_code_to_id = getattr(self...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `vocoder_num_langs`

Occurrences: 1

Context: ...    self.language_embedding = nn.Embedding(config.vocoder_num_langs, config.lang_embed_dim)          self.hifi_gan = ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `vocoder_num_spkrs`

Occurrences: 5

Context: ...     self.speaker_embedding = nn.Embedding(config.vocoder_num_spkrs, config.spkr_embed_dim)         self.language_emb...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `vocoder_offset`

Occurrences: 3

Context: ...2u_pad_token_id, unit_ids, unit_ids - self.config.vocoder_offset         )          vocoder_tgt_lang_id = self.gen...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `vocoder_tgt_lang_id`

Occurrences: 12

Context: ...s - self.config.vocoder_offset         )          vocoder_tgt_lang_id = self.generation_config.vocoder_lang_code_to_id....

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...x is None and self.is_decoder:             logger.warning_once(                 f"Instantiating a decoder {self....

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `waveform_lengths`

Occurrences: 17

Context: ... final audio waveform predicted by the model.     waveform_lengths (`torch.IntTensor` of shape `(batch_size,)`, *opt...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `weight_g`

Occurrences: 4

Context: ...r(self.conv, "parametrizations"):                 weight_g = self.conv.parametrizations.weight.original0    ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `weight_norm`

Occurrences: 22

Context: ...num_conv_pos_embedding_groups,         )          weight_norm = nn.utils.weight_norm         if hasattr(nn.util...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `weight_v`

Occurrences: 4

Context: ...parametrizations.weight.original0                 weight_v = self.conv.parametrizations.weight.original1    ...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `xavier_uniform_`

Occurrences: 2

Context: ...sattr(module, "pos_bias_u"):                 init.xavier_uniform_(module.pos_bias_u)             if hasattr(module,...

[View in documentation](modeling_seamless_m4t.py_docs.md)

### `zero_pad`

Occurrences: 2

Context: ...         # 5. shift matrix b and matrix d         zero_pad = torch.zeros((*scores_bd.size()[:3], 1), device=...

[View in documentation](modeling_seamless_m4t.py_docs.md)

