# Keywords: modeling_speecht5.py

**File**: `src/transformers/models/speecht5/modeling_speecht5.py`
**Keywords extracted**: 465

---

## Keyword Index

### `ACT2FN`

Occurrences: 6

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_speecht5.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, L1Loss  from ... import initia...

[View in documentation](modeling_speecht5.py_docs.md)

### `BaseModelOutput`

Occurrences: 9

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modeling_speecht5.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 6

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,     Seq2SeqLMOutput,     Seq2SeqModelOutput,    ...

[View in documentation](modeling_speecht5.py_docs.md)

### `BoolTensor`

Occurrences: 4

Context: ...attentions: torch.FloatTensor, input_masks: torch.BoolTensor, output_masks: torch.BoolTensor     ) -> torch.Te...

[View in documentation](modeling_speecht5.py_docs.md)

### `Cache`

Occurrences: 16

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_speecht5.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, L1Loss  from ... import initialization as init f...

[View in documentation](modeling_speecht5.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_speecht5.py_docs.md)

### `EmbeddingAccessMixin`

Occurrences: 4

Context: ...pectrogramOutput, ) from ...modeling_utils import EmbeddingAccessMixin, PreTrainedModel from ...utils import auto_docstr...

[View in documentation](modeling_speecht5.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_speecht5.py_docs.md)

### `FloatTensor`

Occurrences: 104

Context: ...= None,         mask_time_indices: Optional[torch.FloatTensor] = None,     ):         extract_features = self.f...

[View in documentation](modeling_speecht5.py_docs.md)

### `GatheredParameters`

Occurrences: 1

Context: ...import deepspeed              with deepspeed.zero.GatheredParameters(self.conv.weight, modifier_rank=0):              ...

[View in documentation](modeling_speecht5.py_docs.md)

### `GenerationConfig`

Occurrences: 1

Context: ...        # but we need to override it so as to do `GenerationConfig` handling in multiple parts of the codebase.     ...

[View in documentation](modeling_speecht5.py_docs.md)

### `GenerationMixin`

Occurrences: 3

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...integrations.deepspeed import is_deepspee...

[View in documentation](modeling_speecht5.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 6

Context: ...sal_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_speecht5.py_docs.md)

### `GroupNorm`

Occurrences: 2

Context: ...extract_activation]          self.layer_norm = nn.GroupNorm(num_groups=self.out_conv_dim, num_channels=self.o...

[View in documentation](modeling_speecht5.py_docs.md)

### `HiFi`

Occurrences: 1

Context: ...tates   @auto_docstring(     custom_intro="""     HiFi-GAN vocoder.     """ ) class SpeechT5HifiGan(PreT...

[View in documentation](modeling_speecht5.py_docs.md)

### `HifiGanResidualBlock`

Occurrences: 2

Context: ...         return_output_lengths,         )   class HifiGanResidualBlock(nn.Module):     def __init__(self, channels, kern...

[View in documentation](modeling_speecht5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... The Fairseq Authors, Microsoft Research, and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_speecht5.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...dden_states + (hidden_states,)              # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_speecht5.py_docs.md)

### `LayerNorm`

Occurrences: 9

Context: ...conv_bias,         )         self.layer_norm = nn.LayerNorm(self.out_conv_dim, elementwise_affine=True)      ...

[View in documentation](modeling_speecht5.py_docs.md)

### `LongTensor`

Occurrences: 46

Context: ...k_length: int,     attention_mask: Optional[torch.LongTensor] = None,     min_masks: int = 0, ) -> np.ndarray:...

[View in documentation](modeling_speecht5.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...              Whether or not to return a [`~utils.ModelOutput`] instead of a plain tuple.         """         o...

[View in documentation](modeling_speecht5.py_docs.md)

### `ModuleList`

Occurrences: 9

Context: ...er']"             )         self.conv_layers = nn.ModuleList(conv_layers)         self.gradient_checkpointing ...

[View in documentation](modeling_speecht5.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...self.decoder.get_input_embeddings()         raise NotImplementedError      def set_input_embeddings(self, value):      ...

[View in documentation](modeling_speecht5.py_docs.md)

### `Optional`

Occurrences: 158

Context: ...peechT5 model."""  import math from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_speecht5.py_docs.md)

### `PreTrainedModel`

Occurrences: 5

Context: ...om ...modeling_utils import EmbeddingAccessMixin, PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_speecht5.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 10

Context: ...an be obtained using [`SpeechT5Tokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_speecht5.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch SpeechT5 model."""  import math from typing impor...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpecAugment`

Occurrences: 6

Context: ... mask spans for a given shape. Used to implement [SpecAugment: A Simple Data Augmentation Method for     ASR](h...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5Attention`

Occurrences: 4

Context: ...s):         self.lm_head = new_embeddings   class SpeechT5Attention(nn.Module):     """     Multi-headed attention fr...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5BatchNormConvLayer`

Occurrences: 2

Context: ...ts_embeds))          return inputs_embeds   class SpeechT5BatchNormConvLayer(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5Config`

Occurrences: 18

Context: ...ring, logging from .configuration_speecht5 import SpeechT5Config, SpeechT5HifiGanConfig   logger = logging.get_log...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5Decoder`

Occurrences: 10

Context: ...       return_dict=return_dict,         )   class SpeechT5Decoder(SpeechT5PreTrainedModel):     """     Transformer...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5DecoderLayer`

Occurrences: 3

Context: ...= (attn_weights,)          return outputs   class SpeechT5DecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5DecoderWithSpeechPrenet`

Occurrences: 4

Context: ...ttentions=all_cross_attentions,         )   class SpeechT5DecoderWithSpeechPrenet(SpeechT5PreTrainedModel):     """     Wrapper aro...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5DecoderWithTextPrenet`

Occurrences: 4

Context: ...sition,         )          return outputs   class SpeechT5DecoderWithTextPrenet(SpeechT5PreTrainedModel):     """     Wrapper aro...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5DecoderWithoutPrenet`

Occurrences: 2

Context: ...sition,         )          return outputs   class SpeechT5DecoderWithoutPrenet(SpeechT5PreTrainedModel):     """     This wrappe...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5Encoder`

Occurrences: 6

Context: ...  init.uniform_(module.masked_spec_embed)   class SpeechT5Encoder(SpeechT5PreTrainedModel):     """     Transformer...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5EncoderLayer`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class SpeechT5EncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5EncoderWithSpeechPrenet`

Occurrences: 6

Context: ...attentions=all_self_attentions,         )   class SpeechT5EncoderWithSpeechPrenet(SpeechT5PreTrainedModel):     """     Wrapper aro...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5EncoderWithTextPrenet`

Occurrences: 4

Context: ...n_dict,         )          return outputs   class SpeechT5EncoderWithTextPrenet(SpeechT5PreTrainedModel):     """     Wrapper aro...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5EncoderWithoutPrenet`

Occurrences: 2

Context: ...n_dict,         )          return outputs   class SpeechT5EncoderWithoutPrenet(SpeechT5PreTrainedModel):     """     This wrappe...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5FeatureEncoder`

Occurrences: 2

Context: ...2Vec2FeatureEncoder with Wav2Vec2->SpeechT5 class SpeechT5FeatureEncoder(nn.Module):     """Construct the features from ra...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5FeatureProjection`

Occurrences: 3

Context: ...c2FeatureProjection with Wav2Vec2->SpeechT5 class SpeechT5FeatureProjection(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5FeedForward`

Occurrences: 3

Context: ...return attn_output, attn_weights_reshaped   class SpeechT5FeedForward(nn.Module):     def __init__(self, config, interm...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5ForSpeechToSpeech`

Occurrences: 4

Context: ...ech encoder and a speech decoder.     """ ) class SpeechT5ForSpeechToSpeech(SpeechT5PreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5ForSpeechToText`

Occurrences: 5

Context: ...peech encoder and a text decoder.     """ ) class SpeechT5ForSpeechToText(SpeechT5PreTrainedModel, GenerationMixin):     _t...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5ForTextToSpeech`

Occurrences: 7

Context: ...(nn.Module):     """     Loss computation used by SpeechT5ForTextToSpeech.     """      def __init__(self, config: SpeechT5...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5GroupNormConvLayer`

Occurrences: 2

Context: ...2GroupNormConvLayer with Wav2Vec2->SpeechT5 class SpeechT5GroupNormConvLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5GuidedMultiheadAttentionLoss`

Occurrences: 2

Context: ...osition,         )         return outputs   class SpeechT5GuidedMultiheadAttentionLoss(nn.Module):     """     Guided attention loss fro...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5HifiGan`

Occurrences: 6

Context: ...mport SpeechT5Processor, SpeechT5ForTextToSpeech, SpeechT5HifiGan, set_seed         >>> import torch          >>> p...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5LayerNormConvLayer`

Occurrences: 2

Context: ...2LayerNormConvLayer with Wav2Vec2->SpeechT5 class SpeechT5LayerNormConvLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5Model`

Occurrences: 7

Context: ...d checkpoints when used in combination with     [`SpeechT5Model`].     """      def __init__(self, config: Speech...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5NoLayerNormConvLayer`

Occurrences: 2

Context: ...oLayerNormConvLayer with Wav2Vec2->SpeechT5 class SpeechT5NoLayerNormConvLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5PositionalConvEmbedding`

Occurrences: 3

Context: ...tionalConvEmbedding with Wav2Vec2->SpeechT5 class SpeechT5PositionalConvEmbedding(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5PreTrainedModel`

Occurrences: 15

Context: ...)          return outputs   @auto_docstring class SpeechT5PreTrainedModel(PreTrainedModel):     config: SpeechT5Config     ...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5Processor`

Occurrences: 16

Context: ...  To prepare the array into `input_values`, the [`SpeechT5Processor`] should be used for padding             and conv...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5RelativePositionalEncoding`

Occurrences: 2

Context: ...mb = self.dropout(emb)         return emb   class SpeechT5RelativePositionalEncoding(torch.nn.Module):     def __init__(self, dim, max...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5SamePadLayer`

Occurrences: 2

Context: ...nv, name="weight", dim=2)          self.padding = SpeechT5SamePadLayer(config.num_conv_pos_embeddings)         self.acti...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5ScaledPositionalEncoding`

Occurrences: 4

Context: ...nspose(1, 2)         return hidden_states   class SpeechT5ScaledPositionalEncoding(nn.Module):     """     Scaled positional encodin...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5SinusoidalPositionalEmbedding`

Occurrences: 3

Context: ...itionalEmbedding with Speech2Text->SpeechT5 class SpeechT5SinusoidalPositionalEmbedding(nn.Module):     """This module produces sinusoida...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5SpectrogramLoss`

Occurrences: 2

Context: ...rid_y - grid_x) ** 2) / (2 * (sigma**2)))   class SpeechT5SpectrogramLoss(nn.Module):     """     Loss computation used by ...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5SpeechDecoderPostnet`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class SpeechT5SpeechDecoderPostnet(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5SpeechDecoderPrenet`

Occurrences: 3

Context: ...ndices] = 0          return hidden_states   class SpeechT5SpeechDecoderPrenet(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5SpeechEncoderPrenet`

Occurrences: 3

Context: ... return hidden_states, norm_hidden_states   class SpeechT5SpeechEncoderPrenet(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5TextDecoderPostnet`

Occurrences: 2

Context: ...     return inputs_embeds, attention_mask   class SpeechT5TextDecoderPostnet(nn.Module, EmbeddingAccessMixin):     def __init_...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5TextDecoderPrenet`

Occurrences: 3

Context: ...puts_embeds)         return inputs_embeds   class SpeechT5TextDecoderPrenet(nn.Module, EmbeddingAccessMixin):     def __init_...

[View in documentation](modeling_speecht5.py_docs.md)

### `SpeechT5TextEncoderPrenet`

Occurrences: 3

Context: ...den_states + layer_output.transpose(1, 2)   class SpeechT5TextEncoderPrenet(nn.Module, EmbeddingAccessMixin):     def __init_...

[View in documentation](modeling_speecht5.py_docs.md)

### `UniSpeechPreTrainedModel`

Occurrences: 2

Context: ... transformers.models.unispeech.modeling_unispeech.UniSpeechPreTrainedModel._get_feature_vector_attention_mask     def _get_f...

[View in documentation](modeling_speecht5.py_docs.md)

### `ValueError`

Occurrences: 14

Context: ...en_id      if pad_token_id is None:         raise ValueError("self.model.config.pad_token_id has to be defined...

[View in documentation](modeling_speecht5.py_docs.md)

### `__init__`

Occurrences: 74

Context: ...ormConvLayer(GradientCheckpointingLayer):     def __init__(self, config, layer_id=0):         super().__init...

[View in documentation](modeling_speecht5.py_docs.md)

### `_compute_mask_indices`

Occurrences: 4

Context: ...om transformers.models.wav2vec2.modeling_wav2vec2._compute_mask_indices def _compute_mask_indices(     shape: tuple[int, ...

[View in documentation](modeling_speecht5.py_docs.md)

### `_consistent_dropout`

Occurrences: 2

Context: ... config.hidden_size, config.hidden_size)      def _consistent_dropout(self, inputs_embeds, p):         mask = torch.ber...

[View in documentation](modeling_speecht5.py_docs.md)

### `_conv_out_length`

Occurrences: 2

Context: ...the convolutional layers         """          def _conv_out_length(input_length, kernel_size, stride):             #...

[View in documentation](modeling_speecht5.py_docs.md)

### `_freeze_parameters`

Occurrences: 2

Context: ...False         self._requires_grad = True      def _freeze_parameters(self):         for param in self.parameters():   ...

[View in documentation](modeling_speecht5.py_docs.md)

### `_generate_speech`

Occurrences: 4

Context: ...tions=outputs.encoder_attentions,         )   def _generate_speech(     model: SpeechT5PreTrainedModel,     input_va...

[View in documentation](modeling_speecht5.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 3

Context: ...msum(dim=-1)[:, -1]         output_lengths = self._get_feat_extract_output_lengths(non_padded_lengths).to(torch.long)         batch_...

[View in documentation](modeling_speecht5.py_docs.md)

### `_get_feature_vector_attention_mask`

Occurrences: 5

Context: ...feature vectors             attention_mask = self._get_feature_vector_attention_mask(                 extract_features.shape[1],      ...

[View in documentation](modeling_speecht5.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module: nn.Module):         """Initialize t...

[View in documentation](modeling_speecht5.py_docs.md)

### `_make_guided_attention_mask`

Occurrences: 2

Context: ...      guided_attn_masks[idx, :olen, :ilen] = self._make_guided_attention_mask(ilen, olen, self.sigma, device)          return g...

[View in documentation](modeling_speecht5.py_docs.md)

### `_make_guided_attention_masks`

Occurrences: 2

Context: ...alue         """         guided_attn_masks = self._make_guided_attention_masks(input_masks, output_masks, attentions.device)    ...

[View in documentation](modeling_speecht5.py_docs.md)

### `_mask_hidden_states`

Occurrences: 3

Context: ...on(extract_features)         hidden_states = self._mask_hidden_states(             hidden_states, mask_time_indices=mas...

[View in documentation](modeling_speecht5.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 3

Context: ...ed_module from ...modeling_attn_mask_utils import _prepare_4d_attention_mask, _prepare_4d_causal_attention_mask from ...modeli...

[View in documentation](modeling_speecht5.py_docs.md)

### `activation_dropout`

Occurrences: 1

Context: ...    self.intermediate_dropout = nn.Dropout(config.activation_dropout)          self.intermediate_dense = nn.Linear(con...

[View in documentation](modeling_speecht5.py_docs.md)

### `all_cross_attentions`

Occurrences: 5

Context: ...tions = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modeling_speecht5.py_docs.md)

### `all_hidden_states`

Occurrences: 14

Context: ...nabled() or is_fsdp_managed_module(self)          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_speecht5.py_docs.md)

### `all_masks`

Occurrences: 2

Context: ... = torch.bernoulli(inputs_embeds[0], p=p)         all_masks = mask.unsqueeze(0).repeat(inputs_embeds.size(0),...

[View in documentation](modeling_speecht5.py_docs.md)

### `all_self_attentions`

Occurrences: 10

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_speecht5.py_docs.md)

### `apply_spec_augment`

Occurrences: 2

Context: ...apers/1904.08779).         """          # `config.apply_spec_augment` can set masking to False         if not getattr(...

[View in documentation](modeling_speecht5.py_docs.md)

### `apply_weight_norm`

Occurrences: 3

Context: ...(kernel_size * dilation - dilation) // 2      def apply_weight_norm(self):         weight_norm = nn.utils.weight_norm...

[View in documentation](modeling_speecht5.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...coder_attention_heads,             dropout=config.attention_dropout,             is_decoder=False,         )         ...

[View in documentation](modeling_speecht5.py_docs.md)

### `attention_mask`

Occurrences: 119

Context: ..._values: torch.Tensor, reduction_factor: int = 1, attention_mask: Optional[torch.Tensor] = None ):     """     Shi...

[View in documentation](modeling_speecht5.py_docs.md)

### `attn_criterion`

Occurrences: 2

Context: ... self.use_guided_attention_loss:             self.attn_criterion = SpeechT5GuidedMultiheadAttentionLoss(config)   ...

[View in documentation](modeling_speecht5.py_docs.md)

### `attn_loss`

Occurrences: 2

Context: ..._factor - 1 :: self.reduction_factor]             attn_loss = self.attn_criterion(attn, input_masks, output_m...

[View in documentation](modeling_speecht5.py_docs.md)

### `attn_output`

Occurrences: 14

Context: ... p=self.dropout, training=self.training)          attn_output = torch.bmm(attn_probs, value_states)          if...

[View in documentation](modeling_speecht5.py_docs.md)

### `attn_probs`

Occurrences: 2

Context: ...            attn_weights_reshaped = None          attn_probs = nn.functional.dropout(attn_weights, p=self.drop...

[View in documentation](modeling_speecht5.py_docs.md)

### `attn_weights`

Occurrences: 17

Context: ...pe)          src_len = key_states.size(1)         attn_weights = torch.bmm(query_states, key_states.transpose(1,...

[View in documentation](modeling_speecht5.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 4

Context: ...nd have to be reused in the following             attn_weights_reshaped = attn_weights.view(bsz, self.num_heads, tgt_len,...

[View in documentation](modeling_speecht5.py_docs.md)

### `auto_docstring`

Occurrences: 12

Context: ...AccessMixin, PreTrainedModel from ...utils import auto_docstring, logging from .configuration_speecht5 import Spee...

[View in documentation](modeling_speecht5.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...(PreTrainedModel):     config: SpeechT5Config     base_model_prefix = "speecht5"     main_input_name = "input_values"...

[View in documentation](modeling_speecht5.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ribe speech         >>> transcription = processor.batch_decode(predicted_ids, skip_special_tokens=True)         ...

[View in documentation](modeling_speecht5.py_docs.md)

### `batch_first`

Occurrences: 3

Context: ...lse torch.nn.utils.rnn.pad_sequence(spectrograms, batch_first=True)         if vocoder is not None:            ...

[View in documentation](modeling_speecht5.py_docs.md)

### `batch_norm`

Occurrences: 2

Context: ...2,             bias=False,         )         self.batch_norm = nn.BatchNorm1d(out_conv_dim)          if layer_...

[View in documentation](modeling_speecht5.py_docs.md)

### `batch_size`

Occurrences: 71

Context: ...                each batch dimension.     """     batch_size, sequence_length = shape      if mask_length < 1:...

[View in documentation](modeling_speecht5.py_docs.md)

### `bce_criterion`

Occurrences: 2

Context: ...        self.l1_criterion = L1Loss()         self.bce_criterion = BCEWithLogitsLoss(pos_weight=torch.tensor(5.0))...

[View in documentation](modeling_speecht5.py_docs.md)

### `bce_loss`

Occurrences: 2

Context: ..._select(masks)          # stop token loss         bce_loss = self.bce_criterion(logits, stop_labels)        ...

[View in documentation](modeling_speecht5.py_docs.md)

### `broadcast_to`

Occurrences: 2

Context: ...dices to masked spans     spec_aug_mask_idxs = np.broadcast_to(         spec_aug_mask_idxs[:, :, None], (batch_s...

[View in documentation](modeling_speecht5.py_docs.md)

### `cache`

Occurrences: 3

Context: ...can subsequently re-use all key/value_states from cache                     curr_past_key_values = past_k...

[View in documentation](modeling_speecht5.py_docs.md)

### `cache_position`

Occurrences: 34

Context: ...         output_attentions: bool = False,         cache_position: Optional[torch.Tensor] = None,     ) -> tuple[to...

[View in documentation](modeling_speecht5.py_docs.md)

### `cache_utils`

Occurrences: 2

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_speecht5.py_docs.md)

### `can_generate`

Occurrences: 2

Context: ...       self.post_init()      @classmethod     def can_generate(cls) -> bool:         # Speecht5 has a unique mod...

[View in documentation](modeling_speecht5.py_docs.md)

### `compute_num_masked_span`

Occurrences: 3

Context: ...g     epsilon = np.random.rand(1).item()      def compute_num_masked_span(input_length):         """Given input length, com...

[View in documentation](modeling_speecht5.py_docs.md)

### `conv_bias`

Occurrences: 3

Context: ...ig.conv_stride[layer_id],             bias=config.conv_bias,         )         self.activation = ACT2FN[confi...

[View in documentation](modeling_speecht5.py_docs.md)

### `conv_dim`

Occurrences: 8

Context: ...er().__init__()         self.in_conv_dim = config.conv_dim[layer_id - 1] if layer_id > 0 else 1         self...

[View in documentation](modeling_speecht5.py_docs.md)

### `conv_kernel`

Occurrences: 4

Context: ...self.out_conv_dim,             kernel_size=config.conv_kernel[layer_id],             stride=config.conv_stride[...

[View in documentation](modeling_speecht5.py_docs.md)

### `conv_layer`

Occurrences: 2

Context: ...  hidden_states.requires_grad = True          for conv_layer in self.conv_layers:             hidden_states = ...

[View in documentation](modeling_speecht5.py_docs.md)

### `conv_layers`

Occurrences: 5

Context: ... config.feat_extract_norm == "group":             conv_layers = [SpeechT5GroupNormConvLayer(config, layer_id=0)...

[View in documentation](modeling_speecht5.py_docs.md)

### `conv_post`

Occurrences: 4

Context: ...dilation, config.leaky_relu_slope))          self.conv_post = nn.Conv1d(channels, 1, kernel_size=7, stride=1,...

[View in documentation](modeling_speecht5.py_docs.md)

### `conv_pre`

Occurrences: 4

Context: ...samples = len(config.upsample_rates)         self.conv_pre = nn.Conv1d(             config.model_in_dim,    ...

[View in documentation](modeling_speecht5.py_docs.md)

### `conv_stride`

Occurrences: 4

Context: ....conv_kernel[layer_id],             stride=config.conv_stride[layer_id],             bias=config.conv_bias,    ...

[View in documentation](modeling_speecht5.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 2

Context: ...tokens remain padded.         position_ids = self.create_position_ids_from_input_ids(input_ids, self.padding_idx, past_key_values_leng...

[View in documentation](modeling_speecht5.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_speecht5.py_docs.md)

### `cross_attentions`

Occurrences: 36

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_states = curr_past_key_values.lay...

[View in documentation](modeling_speecht5.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ..._states)          # Cross-Attention Block         cross_attn_weights = None         if encoder_hidden_states is not No...

[View in documentation](modeling_speecht5.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...l key/value_states from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_speecht5.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_speecht5.py_docs.md)

### `custom_intro`

Occurrences: 6

Context: ..._loss          return loss   @auto_docstring(     custom_intro="""     The bare SpeechT5 Encoder-Decoder Model o...

[View in documentation](modeling_speecht5.py_docs.md)

### `datasets`

Occurrences: 3

Context: ...ocessor, SpeechT5ForSpeechToText         >>> from datasets import load_dataset          >>> dataset = load_d...

[View in documentation](modeling_speecht5.py_docs.md)

### `decoder_args`

Occurrences: 3

Context: ...er, SpeechT5DecoderWithSpeechPrenet):             decoder_args = {"speaker_embeddings": speaker_embeddings}     ...

[View in documentation](modeling_speecht5.py_docs.md)

### `decoder_attention_heads`

Occurrences: 8

Context: ...=config.hidden_size,             num_heads=config.decoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_speecht5.py_docs.md)

### `decoder_attention_mask`

Occurrences: 19

Context: ...ut_values: Optional[torch.Tensor] = None,         decoder_attention_mask: Optional[torch.LongTensor] = None,         encod...

[View in documentation](modeling_speecht5.py_docs.md)

### `decoder_attentions`

Occurrences: 7

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_speecht5.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 1

Context: ...feed_forward = SpeechT5FeedForward(config, config.decoder_ffn_dim)         self.final_layer_norm = nn.LayerNorm(con...

[View in documentation](modeling_speecht5.py_docs.md)

### `decoder_hidden_states`

Occurrences: 13

Context: ...seModelOutputWithPastAndCrossAttentions]:         decoder_hidden_states = self.prenet(input_values, speaker_embeddings)  ...

[View in documentation](modeling_speecht5.py_docs.md)

### `decoder_input_ids`

Occurrences: 10

Context: ...           raise ValueError("You have to specify `decoder_input_ids`")          past_key_values_length = 0 if past_ke...

[View in documentation](modeling_speecht5.py_docs.md)

### `decoder_input_values`

Occurrences: 25

Context: ..._mask: Optional[torch.LongTensor] = None,         decoder_input_values: Optional[torch.Tensor] = None,         decoder_a...

[View in documentation](modeling_speecht5.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states is not None) else None          for idx, decoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_speecht5.py_docs.md)

### `decoder_layerdrop`

Occurrences: 1

Context: ....__init__(config)         self.layerdrop = config.decoder_layerdrop          self.layers = nn.ModuleList([SpeechT5Dec...

[View in documentation](modeling_speecht5.py_docs.md)

### `decoder_layers`

Occurrences: 8

Context: ..."""     Transformer decoder consisting of *config.decoder_layers* layers. Each layer is a [`SpeechT5DecoderLayer`]...

[View in documentation](modeling_speecht5.py_docs.md)

### `decoder_out`

Occurrences: 4

Context: ...on the last element of the prenet output.         decoder_out = model.speecht5.decoder.wrapped_decoder(        ...

[View in documentation](modeling_speecht5.py_docs.md)

### `decoder_outputs`

Occurrences: 7

Context: ...     else:             decoder_args = {}          decoder_outputs = self.decoder(             input_values=decoder_...

[View in documentation](modeling_speecht5.py_docs.md)

### `decoder_start_token_id`

Occurrences: 3

Context: ...right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     Shift input ids one token to t...

[View in documentation](modeling_speecht5.py_docs.md)

### `deepspeed`

Occurrences: 6

Context: ...ation import GenerationMixin from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...integra...

[View in documentation](modeling_speecht5.py_docs.md)

### `div_term`

Occurrences: 3

Context: ...n = torch.arange(0, max_len).unsqueeze(1)         div_term = torch.exp(torch.arange(0, dim, 2, dtype=torch.i...

[View in documentation](modeling_speecht5.py_docs.md)

### `dropout_probability`

Occurrences: 4

Context: ...lse             if self.training:                 dropout_probability = torch.rand([])                 skip_the_layer =...

[View in documentation](modeling_speecht5.py_docs.md)

### `dummy_mask_idx`

Occurrences: 3

Context: ...n which we can use as a dummy mask id             dummy_mask_idx = sequence_length - 1         else:             d...

[View in documentation](modeling_speecht5.py_docs.md)

### `elementwise_affine`

Occurrences: 1

Context: ...self.layer_norm = nn.LayerNorm(self.out_conv_dim, elementwise_affine=True)         self.activation = ACT2FN[config.fea...

[View in documentation](modeling_speecht5.py_docs.md)

### `emb_weights`

Occurrences: 4

Context: ... int, padding_idx: Optional[int] = None):         emb_weights = self.get_embedding(num_embeddings, embedding_di...

[View in documentation](modeling_speecht5.py_docs.md)

### `embed_dim`

Occurrences: 20

Context: ...     """      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: Op...

[View in documentation](modeling_speecht5.py_docs.md)

### `embed_positions`

Occurrences: 4

Context: ...g.hidden_size, config.pad_token_id)          self.embed_positions = SpeechT5SinusoidalPositionalEmbedding(         ...

[View in documentation](modeling_speecht5.py_docs.md)

### `embed_scale`

Occurrences: 2

Context: ...n.Dropout(config.positional_dropout)         self.embed_scale = math.sqrt(config.hidden_size) if config.scale_e...

[View in documentation](modeling_speecht5.py_docs.md)

### `embed_tokens`

Occurrences: 5

Context: ...nit__()         self.config = config         self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_speecht5.py_docs.md)

### `embedding_dim`

Occurrences: 10

Context: ...h."""      def __init__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[int] = None):        ...

[View in documentation](modeling_speecht5.py_docs.md)

### `encode_positions`

Occurrences: 4

Context: ...er_prenet_units, config.hidden_size)         self.encode_positions = SpeechT5ScaledPositionalEncoding(             c...

[View in documentation](modeling_speecht5.py_docs.md)

### `encoder_attention_heads`

Occurrences: 3

Context: ...=config.hidden_size,             num_heads=config.encoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_speecht5.py_docs.md)

### `encoder_attention_mask`

Occurrences: 30

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_speecht5.py_docs.md)

### `encoder_attentions`

Occurrences: 7

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )   @auto_doc...

[View in documentation](modeling_speecht5.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ...en_size, eps=config.layer_norm_eps)          self.encoder_attn = SpeechT5Attention(             config.hidden_si...

[View in documentation](modeling_speecht5.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...      layer_idx=layer_idx,         )         self.encoder_attn_layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_speecht5.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...feed_forward = SpeechT5FeedForward(config, config.encoder_ffn_dim)         self.final_layer_norm = nn.LayerNorm(con...

[View in documentation](modeling_speecht5.py_docs.md)

### `encoder_hidden_states`

Occurrences: 28

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modeling_speecht5.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 12

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_speecht5.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ... if output_attentions else None          for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_speecht5.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ...g.hidden_dropout)         self.layerdrop = config.encoder_layerdrop          self.layers = nn.ModuleList([SpeechT5Enc...

[View in documentation](modeling_speecht5.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* layers. Each layer is a [`SpeechT5EncoderLayer`]...

[View in documentation](modeling_speecht5.py_docs.md)

### `encoder_max_relative_position`

Occurrences: 1

Context: ...en_size // config.encoder_attention_heads, config.encoder_max_relative_position         )          self.gradient_checkpointing = ...

[View in documentation](modeling_speecht5.py_docs.md)

### `encoder_out`

Occurrences: 3

Context: ...tention_mask      bsz = input_values.size(0)      encoder_out = model.speecht5.encoder(         input_values=in...

[View in documentation](modeling_speecht5.py_docs.md)

### `encoder_outputs`

Occurrences: 26

Context: ..._mask: Optional[torch.LongTensor] = None,         encoder_outputs: Optional[tuple[tuple[torch.FloatTensor]]] = None...

[View in documentation](modeling_speecht5.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):                 Sequ...

[View in documentation](modeling_speecht5.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...ecoder-input-ids)              SpeechT5 uses the `eos_token_id` as the starting token for `decoder_input_ids` ge...

[View in documentation](modeling_speecht5.py_docs.md)

### `extract_features`

Occurrences: 6

Context: ...ptional[torch.FloatTensor] = None,     ):         extract_features = self.feature_encoder(input_values)         extr...

[View in documentation](modeling_speecht5.py_docs.md)

### `fairseq`

Occurrences: 1

Context: ...       symbols are ignored. This is modified from fairseq's `utils.make_positions`.          Args:         ...

[View in documentation](modeling_speecht5.py_docs.md)

### `feat_extract_activation`

Occurrences: 4

Context: ...        )         self.activation = ACT2FN[config.feat_extract_activation]      def forward(self, hidden_states):         h...

[View in documentation](modeling_speecht5.py_docs.md)

### `feat_extract_norm`

Occurrences: 4

Context: ...g):         super().__init__()          if config.feat_extract_norm == "group":             conv_layers = [SpeechT5Gr...

[View in documentation](modeling_speecht5.py_docs.md)

### `feat_out`

Occurrences: 3

Context: ...it__()         self.config = config          self.feat_out = nn.Linear(config.hidden_size, config.num_mel_bi...

[View in documentation](modeling_speecht5.py_docs.md)

### `feat_proj_dropout`

Occurrences: 1

Context: ...en_size)         self.dropout = nn.Dropout(config.feat_proj_dropout)      def forward(self, hidden_states):         #...

[View in documentation](modeling_speecht5.py_docs.md)

### `feature_encoder`

Occurrences: 3

Context: ...nit__()         self.config = config         self.feature_encoder = SpeechT5FeatureEncoder(config)         self.fea...

[View in documentation](modeling_speecht5.py_docs.md)

### `feature_projection`

Occurrences: 2

Context: ...der = SpeechT5FeatureEncoder(config)         self.feature_projection = SpeechT5FeatureProjection(config)          # mo...

[View in documentation](modeling_speecht5.py_docs.md)

### `feature_size`

Occurrences: 2

Context: ...atTensor` of shape `(batch_size, sequence_length, feature_size)`):                 Features extracted from the s...

[View in documentation](modeling_speecht5.py_docs.md)

### `feature_vector_length`

Occurrences: 2

Context: ...     def _get_feature_vector_attention_mask(self, feature_vector_length: int, attention_mask: torch.LongTensor):         ...

[View in documentation](modeling_speecht5.py_docs.md)

### `feed_forward`

Occurrences: 4

Context: ...den_size, eps=config.layer_norm_eps)         self.feed_forward = SpeechT5FeedForward(config, config.encoder_ffn_...

[View in documentation](modeling_speecht5.py_docs.md)

### `final_layer`

Occurrences: 2

Context: ...net_layers)             ]         )          self.final_layer = nn.Linear(config.speech_decoder_prenet_units, c...

[View in documentation](modeling_speecht5.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...ward(config, config.encoder_ffn_dim)         self.final_layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_speecht5.py_docs.md)

### `forward`

Occurrences: 38

Context: ...= ACT2FN[config.feat_extract_activation]      def forward(self, hidden_states):         hidden_states = sel...

[View in documentation](modeling_speecht5.py_docs.md)

### `freeze_feature_encoder`

Occurrences: 7

Context: ...          config.pad_token_id,         )      def freeze_feature_encoder(self):         self.feature_encoder._freeze_param...

[View in documentation](modeling_speecht5.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...lows:"                 " `SpeechT5ForSpeechToText.from_pretrained(..., vocab_size=vocab_size)`. or define `vocab_si...

[View in documentation](modeling_speecht5.py_docs.md)

### `generate`

Occurrences: 11

Context: ...rue):             return hidden_states          # generate indices & apply SpecAugment along time axis      ...

[View in documentation](modeling_speecht5.py_docs.md)

### `generate_speech`

Occurrences: 3

Context: ..._lengths,         )      @torch.no_grad()     def generate_speech(         self,         input_ids: torch.LongTenso...

[View in documentation](modeling_speecht5.py_docs.md)

### `get_decoder`

Occurrences: 6

Context: ...      return self.speecht5.get_encoder()      def get_decoder(self):         return self.speecht5.get_decoder()...

[View in documentation](modeling_speecht5.py_docs.md)

### `get_default_dtype`

Occurrences: 1

Context: ...b[padding_idx, :] = 0         return emb.to(torch.get_default_dtype())      @torch.no_grad()     def forward(self, in...

[View in documentation](modeling_speecht5.py_docs.md)

### `get_embedding`

Occurrences: 2

Context: ...Optional[int] = None):         emb_weights = self.get_embedding(num_embeddings, embedding_dim, padding_idx)      ...

[View in documentation](modeling_speecht5.py_docs.md)

### `get_encoder`

Occurrences: 9

Context: ...self.decoder.set_input_embeddings(value)      def get_encoder(self):         return self.encoder      def freez...

[View in documentation](modeling_speecht5.py_docs.md)

### `get_input_embeddings`

Occurrences: 7

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.prenet.get_input_embed...

[View in documentation](modeling_speecht5.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...5Config, SpeechT5HifiGanConfig   logger = logging.get_logger(__name__)   _HIDDEN_STATES_START_POSITION = 1  # ...

[View in documentation](modeling_speecht5.py_docs.md)

### `get_output_embeddings`

Occurrences: 3

Context: ...      return self.lm_head(hidden_states)      def get_output_embeddings(self):         # Post-net has no token embeddings...

[View in documentation](modeling_speecht5.py_docs.md)

### `get_padding`

Occurrences: 3

Context: ...ion=dilation[i],                     padding=self.get_padding(kernel_size, dilation[i]),                 )     ...

[View in documentation](modeling_speecht5.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...0 if past_key_values is None else past_key_values.get_seq_length()         positions = self.embed_positions(input_...

[View in documentation](modeling_speecht5.py_docs.md)

### `gradient_checkpointing`

Occurrences: 5

Context: ..._layers = nn.ModuleList(conv_layers)         self.gradient_checkpointing = False         self._requires_grad = True      d...

[View in documentation](modeling_speecht5.py_docs.md)

### `grid_x`

Occurrences: 4

Context: ...h, output_length, sigma, device):         grid_y, grid_x = torch.meshgrid(             torch.arange(input_...

[View in documentation](modeling_speecht5.py_docs.md)

### `grid_y`

Occurrences: 4

Context: ...ut_length, output_length, sigma, device):         grid_y, grid_x = torch.meshgrid(             torch.arang...

[View in documentation](modeling_speecht5.py_docs.md)

### `guided_attention_loss_num_heads`

Occurrences: 3

Context: ...s = config.use_guided_attention_loss         self.guided_attention_loss_num_heads = config.guided_attention_loss_num_heads         ...

[View in documentation](modeling_speecht5.py_docs.md)

### `guided_attention_loss_scale`

Occurrences: 1

Context: ..._attention_loss_sigma         self.scale = config.guided_attention_loss_scale      def forward(         self, attentions: torch...

[View in documentation](modeling_speecht5.py_docs.md)

### `guided_attention_loss_sigma`

Occurrences: 1

Context: ...   super().__init__()         self.sigma = config.guided_attention_loss_sigma         self.scale = config.guided_attention_loss...

[View in documentation](modeling_speecht5.py_docs.md)

### `guided_attn_masks`

Occurrences: 5

Context: ...h.Tensor` with the loss value         """         guided_attn_masks = self._make_guided_attention_masks(input_masks, ...

[View in documentation](modeling_speecht5.py_docs.md)

### `half_dim`

Occurrences: 3

Context: ... "Attention Is All You Need".         """         half_dim = embedding_dim // 2         emb = math.log(10000...

[View in documentation](modeling_speecht5.py_docs.md)

### `head_dim`

Occurrences: 11

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads          if (self.head_d...

[View in documentation](modeling_speecht5.py_docs.md)

### `hidden_act`

Occurrences: 3

Context: ..., intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_speecht5.py_docs.md)

### `hidden_dropout`

Occurrences: 4

Context: ...)         self.output_dropout = nn.Dropout(config.hidden_dropout)      def forward(self, hidden_states):         h...

[View in documentation](modeling_speecht5.py_docs.md)

### `hidden_size`

Occurrences: 37

Context: ...        self.conv = nn.Conv1d(             config.hidden_size,             config.hidden_size,             kern...

[View in documentation](modeling_speecht5.py_docs.md)

### `hidden_state`

Occurrences: 1

Context: ...rom the config (stored in the class) rather than `hidden_state` because `attn_output` can be         # partition...

[View in documentation](modeling_speecht5.py_docs.md)

### `hidden_states`

Occurrences: 235

Context: ...g.feat_extract_activation]      def forward(self, hidden_states):         hidden_states = self.conv(hidden_states...

[View in documentation](modeling_speecht5.py_docs.md)

### `https`

Occurrences: 15

Context: ...t: A Simple Data Augmentation Method for     ASR](https://huggingface.co/papers/1904.08779). Note that th...

[View in documentation](modeling_speecht5.py_docs.md)

### `in_channels`

Occurrences: 2

Context: ...qrt(1 / (module.conv.kernel_size[0] * module.conv.in_channels)),             )             init.constant_(modul...

[View in documentation](modeling_speecht5.py_docs.md)

### `in_conv_dim`

Occurrences: 9

Context: ...er_id=0):         super().__init__()         self.in_conv_dim = config.conv_dim[layer_id - 1] if layer_id > 0 e...

[View in documentation](modeling_speecht5.py_docs.md)

### `in_features`

Occurrences: 1

Context: ...:             k = math.sqrt(1 / module.projection.in_features)             init.uniform_(module.projection.weig...

[View in documentation](modeling_speecht5.py_docs.md)

### `incremental_indices`

Occurrences: 2

Context: ...   mask = input_ids.ne(padding_idx).int()         incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past...

[View in documentation](modeling_speecht5.py_docs.md)

### `index_select`

Occurrences: 1

Context: ...m, self.padding_idx)          return self.weights.index_select(0, position_ids.view(-1)).view(bsz, seq_len, -1)....

[View in documentation](modeling_speecht5.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...tsLoss, CrossEntropyLoss, L1Loss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_speecht5.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ...itialize the weights"""         std = self.config.initializer_range         if isinstance(module, SpeechT5PositionalC...

[View in documentation](modeling_speecht5.py_docs.md)

### `input_ids`

Occurrences: 39

Context: ...ng_bart.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_t...

[View in documentation](modeling_speecht5.py_docs.md)

### `input_length`

Occurrences: 14

Context: ...m.rand(1).item()      def compute_num_masked_span(input_length):         """Given input length, compute how many...

[View in documentation](modeling_speecht5.py_docs.md)

### `input_lengths`

Occurrences: 8

Context: ...    # compute number of masked spans in batch     input_lengths = (         attention_mask.detach().sum(-1).tolis...

[View in documentation](modeling_speecht5.py_docs.md)

### `input_masks`

Occurrences: 10

Context: ...ard(         self, attentions: torch.FloatTensor, input_masks: torch.BoolTensor, output_masks: torch.BoolTensor...

[View in documentation](modeling_speecht5.py_docs.md)

### `input_modalities`

Occurrences: 2

Context: ...peecht5"     main_input_name = "input_values"     input_modalities = "audio"     supports_gradient_checkpointing = T...

[View in documentation](modeling_speecht5.py_docs.md)

### `input_sequence_length`

Occurrences: 8

Context: ...tch_size, layers * heads, output_sequence_length, input_sequence_length)`):                 Batch of multi-head attention...

[View in documentation](modeling_speecht5.py_docs.md)

### `input_shape`

Occurrences: 5

Context: ... ):         if input_ids is not None:             input_shape = input_ids.size()             input_ids = input_...

[View in documentation](modeling_speecht5.py_docs.md)

### `input_values`

Occurrences: 53

Context: ...ted_input_ids   def shift_spectrograms_right(     input_values: torch.Tensor, reduction_factor: int = 1, attenti...

[View in documentation](modeling_speecht5.py_docs.md)

### `inputs_embeds`

Occurrences: 29

Context: ...g.hidden_size)      def _consistent_dropout(self, inputs_embeds, p):         mask = torch.bernoulli(inputs_embeds...

[View in documentation](modeling_speecht5.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_speecht5.py_docs.md)

### `intermediate_dense`

Occurrences: 2

Context: ....Dropout(config.activation_dropout)          self.intermediate_dense = nn.Linear(config.hidden_size, intermediate_size...

[View in documentation](modeling_speecht5.py_docs.md)

### `intermediate_dropout`

Occurrences: 2

Context: ...te_size):         super().__init__()         self.intermediate_dropout = nn.Dropout(config.activation_dropout)          ...

[View in documentation](modeling_speecht5.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...orward(nn.Module):     def __init__(self, config, intermediate_size):         super().__init__()         self.interme...

[View in documentation](modeling_speecht5.py_docs.md)

### `is_batched`

Occurrences: 3

Context: ...= (spectrogram - self.mean) / self.scale          is_batched = spectrogram.dim() == 3         if not is_batche...

[View in documentation](modeling_speecht5.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None          bsz, tgt_...

[View in documentation](modeling_speecht5.py_docs.md)

### `is_decoder`

Occurrences: 6

Context: ...,         dropout: Optional[float] = 0.0,         is_decoder: Optional[bool] = False,         bias: Optional[b...

[View in documentation](modeling_speecht5.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 4

Context: ...rationMixin from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_...

[View in documentation](modeling_speecht5.py_docs.md)

### `is_fsdp_managed_module`

Occurrences: 3

Context: ...ed_zero3_enabled from ...integrations.fsdp import is_fsdp_managed_module from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modeling_speecht5.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...elf.q_proj(hidden_states) * self.scaling          is_updated = False         if past_key_values is not None:  ...

[View in documentation](modeling_speecht5.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...         self.layer_idx = layer_idx          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_speecht5.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv1d):             init.kaiming_normal_(module.weight)             if module.bias is not ...

[View in documentation](modeling_speecht5.py_docs.md)

### `kernel_size`

Occurrences: 26

Context: ...v_dim,             self.out_conv_dim,             kernel_size=config.conv_kernel[layer_id],             stride=...

[View in documentation](modeling_speecht5.py_docs.md)

### `key_states`

Occurrences: 10

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_speecht5.py_docs.md)

### `key_value_states`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_speecht5.py_docs.md)

### `kv_cache`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).                  Contains pre-computed hidden-s...

[View in documentation](modeling_speecht5.py_docs.md)

### `last_decoder_output`

Occurrences: 3

Context: ...at(decoder_out.cross_attentions, dim=0))          last_decoder_output = decoder_out.last_hidden_state.squeeze(1)       ...

[View in documentation](modeling_speecht5.py_docs.md)

### `last_hidden_state`

Occurrences: 8

Context: ...one)          return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_speecht5.py_docs.md)

### `layer_id`

Occurrences: 25

Context: ...eckpointingLayer):     def __init__(self, config, layer_id=0):         super().__init__()         self.in_co...

[View in documentation](modeling_speecht5.py_docs.md)

### `layer_idx`

Occurrences: 14

Context: ...lse,         bias: Optional[bool] = True,         layer_idx: Optional[bool] = None,     ):         super().__...

[View in documentation](modeling_speecht5.py_docs.md)

### `layer_norm`

Occurrences: 10

Context: ...    bias=config.conv_bias,         )         self.layer_norm = nn.LayerNorm(self.out_conv_dim, elementwise_aff...

[View in documentation](modeling_speecht5.py_docs.md)

### `layer_norm_eps`

Occurrences: 7

Context: ...rm = nn.LayerNorm(config.conv_dim[-1], eps=config.layer_norm_eps)         self.projection = nn.Linear(config.conv_...

[View in documentation](modeling_speecht5.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...stnet(self, hidden_states: torch.Tensor):         layer_output = hidden_states.transpose(1, 2)         for layer...

[View in documentation](modeling_speecht5.py_docs.md)

### `layer_outputs`

Occurrences: 8

Context: ...d zero3 all gpus must run in sync                 layer_outputs = encoder_layer(                     hidden_state...

[View in documentation](modeling_speecht5.py_docs.md)

### `leaky_relu`

Occurrences: 4

Context: ..._states             hidden_states = nn.functional.leaky_relu(hidden_states, self.leaky_relu_slope)            ...

[View in documentation](modeling_speecht5.py_docs.md)

### `leaky_relu_slope`

Occurrences: 7

Context: ...elf, channels, kernel_size=3, dilation=(1, 3, 5), leaky_relu_slope=0.1):         super().__init__()         self.lea...

[View in documentation](modeling_speecht5.py_docs.md)

### `librispeech_asr_demo`

Occurrences: 2

Context: ...oad_dataset(         ...     "hf-internal-testing/librispeech_asr_demo", "clean", split="validation"         ... )  # do...

[View in documentation](modeling_speecht5.py_docs.md)

### `lm_head`

Occurrences: 6

Context: ...nit__()         self.config = config         self.lm_head = nn.Linear(config.hidden_size, config.vocab_size...

[View in documentation](modeling_speecht5.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ...5ForSpeechToText         >>> from datasets import load_dataset          >>> dataset = load_dataset(         ... ...

[View in documentation](modeling_speecht5.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             loss = loss_fct(...

[View in documentation](modeling_speecht5.py_docs.md)

### `main_input_name`

Occurrences: 3

Context: ...chT5Config     base_model_prefix = "speecht5"     main_input_name = "input_values"     input_modalities = "audio"  ...

[View in documentation](modeling_speecht5.py_docs.md)

### `make_positions`

Occurrences: 1

Context: ...e ignored. This is modified from fairseq's `utils.make_positions`.          Args:             x: torch.Tensor x:  ...

[View in documentation](modeling_speecht5.py_docs.md)

### `make_weights`

Occurrences: 3

Context: ...      self.padding_idx = padding_idx         self.make_weights(num_positions + self.offset, embedding_dim, paddi...

[View in documentation](modeling_speecht5.py_docs.md)

### `mask_feature_indices`

Occurrences: 6

Context: ... apply SpecAugment along feature axis             mask_feature_indices = _compute_mask_indices(                 (batch_s...

[View in documentation](modeling_speecht5.py_docs.md)

### `mask_feature_length`

Occurrences: 1

Context: ...ure_prob,                 mask_length=self.config.mask_feature_length,                 min_masks=self.config.mask_featu...

[View in documentation](modeling_speecht5.py_docs.md)

### `mask_feature_min_masks`

Occurrences: 1

Context: ...ure_length,                 min_masks=self.config.mask_feature_min_masks,             )             mask_feature_indices =...

[View in documentation](modeling_speecht5.py_docs.md)

### `mask_feature_prob`

Occurrences: 3

Context: ...         if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Pa...

[View in documentation](modeling_speecht5.py_docs.md)

### `mask_length`

Occurrences: 24

Context: ...shape: tuple[int, int],     mask_prob: float,     mask_length: int,     attention_mask: Optional[torch.LongTens...

[View in documentation](modeling_speecht5.py_docs.md)

### `mask_prob`

Occurrences: 7

Context: ...ute_mask_indices(     shape: tuple[int, int],     mask_prob: float,     mask_length: int,     attention_mask:...

[View in documentation](modeling_speecht5.py_docs.md)

### `mask_time_indices`

Occurrences: 11

Context: ..._mask: Optional[torch.LongTensor] = None,         mask_time_indices: Optional[torch.FloatTensor] = None,     ):      ...

[View in documentation](modeling_speecht5.py_docs.md)

### `mask_time_length`

Occurrences: 1

Context: ...ime_prob,                 mask_length=self.config.mask_time_length,                 attention_mask=attention_mask,  ...

[View in documentation](modeling_speecht5.py_docs.md)

### `mask_time_min_masks`

Occurrences: 1

Context: ...ntion_mask,                 min_masks=self.config.mask_time_min_masks,             )             mask_time_indices = to...

[View in documentation](modeling_speecht5.py_docs.md)

### `mask_time_prob`

Occurrences: 3

Context: ...ng vector if mask prob is > 0.0         if config.mask_time_prob > 0.0 or config.mask_feature_prob > 0.0:         ...

[View in documentation](modeling_speecht5.py_docs.md)

### `masked_fill_`

Occurrences: 2

Context: ...in labels by `pad_token_id`     shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)      ret...

[View in documentation](modeling_speecht5.py_docs.md)

### `masked_select`

Occurrences: 6

Context: ...sks * attentions         loss = torch.mean(losses.masked_select(masks))         return self.scale * loss      def...

[View in documentation](modeling_speecht5.py_docs.md)

### `masked_spec_embed`

Occurrences: 5

Context: ... config.mask_feature_prob > 0.0:             self.masked_spec_embed = nn.Parameter(torch.Tensor(config.hidden_size).u...

[View in documentation](modeling_speecht5.py_docs.md)

### `math`

Occurrences: 7

Context: ...he License. """PyTorch SpeechT5 model."""  import math from typing import Optional, Union  import numpy ...

[View in documentation](modeling_speecht5.py_docs.md)

### `max_len`

Occurrences: 3

Context: ...895     """      def __init__(self, dropout, dim, max_len=5000):         pe = torch.zeros(max_len, dim)    ...

[View in documentation](modeling_speecht5.py_docs.md)

### `max_length`

Occurrences: 10

Context: ...ing(torch.nn.Module):     def __init__(self, dim, max_length=1000):         super().__init__()         self.di...

[View in documentation](modeling_speecht5.py_docs.md)

### `max_num_masked_span`

Occurrences: 7

Context: ...th), dtype=bool)     spec_aug_mask_idxs = []      max_num_masked_span = compute_num_masked_span(sequence_length)      i...

[View in documentation](modeling_speecht5.py_docs.md)

### `max_pos`

Occurrences: 3

Context: ... )          # expand embeddings if needed         max_pos = self.padding_idx + 1 + seq_len         if max_p...

[View in documentation](modeling_speecht5.py_docs.md)

### `max_speech_positions`

Occurrences: 2

Context: ...SinusoidalPositionalEmbedding(             config.max_speech_positions + config.pad_token_id + 1,             config.hid...

[View in documentation](modeling_speecht5.py_docs.md)

### `max_text_positions`

Occurrences: 2

Context: ...           config.hidden_size,             config.max_text_positions,         )      def forward(self, input_ids: torc...

[View in documentation](modeling_speecht5.py_docs.md)

### `meet_index`

Occurrences: 3

Context: ...postnet.postnet(spectrograms)                 for meet_index in meet_indexes:                     result_spect...

[View in documentation](modeling_speecht5.py_docs.md)

### `meet_indexes`

Occurrences: 6

Context: ...ch.sum(prob, dim=-1) >= threshold                 meet_indexes = torch.where(meet_thresholds)[0].tolist()       ...

[View in documentation](modeling_speecht5.py_docs.md)

### `meet_thresholds`

Occurrences: 2

Context: ...tch.             if idx < maxlen:                 meet_thresholds = torch.sum(prob, dim=-1) >= threshold           ...

[View in documentation](modeling_speecht5.py_docs.md)

### `min_masks`

Occurrences: 5

Context: ...tion_mask: Optional[torch.LongTensor] = None,     min_masks: int = 0, ) -> np.ndarray:     """     Computes r...

[View in documentation](modeling_speecht5.py_docs.md)

### `model_in_dim`

Occurrences: 5

Context: ...    self.conv_pre = nn.Conv1d(             config.model_in_dim,             config.upsample_initial_channel,    ...

[View in documentation](modeling_speecht5.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...ations.fsdp import is_fsdp_managed_module from ...modeling_attn_mask_utils import _prepare_4d_attention_mask, _prepare_4d_ca...

[View in documentation](modeling_speecht5.py_docs.md)

### `modeling_bart`

Occurrences: 1

Context: ...ocstring   # Copied from transformers.models.bart.modeling_bart.shift_tokens_right def shift_tokens_right(input_i...

[View in documentation](modeling_speecht5.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...n_mask, _prepare_4d_causal_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_speecht5.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_speecht5.py_docs.md)

### `modeling_speech_to_text`

Occurrences: 1

Context: ... # Copied from transformers.models.speech_to_text.modeling_speech_to_text.Speech2TextSinusoidalPositionalEmbedding with Spe...

[View in documentation](modeling_speecht5.py_docs.md)

### `modeling_unispeech`

Occurrences: 2

Context: ...      # Copied from transformers.models.unispeech.modeling_unispeech.UniSpeechPreTrainedModel._get_feature_vector_atte...

[View in documentation](modeling_speecht5.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...elOutput,     Seq2SeqSpectrogramOutput, ) from ...modeling_utils import EmbeddingAccessMixin, PreTrainedModel from...

[View in documentation](modeling_speecht5.py_docs.md)

### `modifier_rank`

Occurrences: 1

Context: ...epspeed.zero.GatheredParameters(self.conv.weight, modifier_rank=0):                 self.conv = weight_norm(self....

[View in documentation](modeling_speecht5.py_docs.md)

### `new_embeddings`

Occurrences: 4

Context: ...self.lm_head      def set_output_embeddings(self, new_embeddings):         self.lm_head = new_embeddings   class S...

[View in documentation](modeling_speecht5.py_docs.md)

### `new_spectrogram`

Occurrences: 2

Context: ...utput sequence with the new mel spectrum.         new_spectrogram = spectrum[:, -1, :].view(bsz, 1, model.config.nu...

[View in documentation](modeling_speecht5.py_docs.md)

### `new_zeros`

Occurrences: 3

Context: ... right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifted_input_ids[:, 1:] = i...

[View in documentation](modeling_speecht5.py_docs.md)

### `no_grad`

Occurrences: 5

Context: ...urn emb.to(torch.get_default_dtype())      @torch.no_grad()     def forward(self, input_ids: torch.Tensor, ...

[View in documentation](modeling_speecht5.py_docs.md)

### `non_padded_lengths`

Occurrences: 2

Context: ... able to run         # on inference mode.         non_padded_lengths = attention_mask.cumsum(dim=-1)[:, -1]         ou...

[View in documentation](modeling_speecht5.py_docs.md)

### `norm_hidden_states`

Occurrences: 3

Context: ...hidden states are needed for quantization         norm_hidden_states = self.layer_norm(hidden_states)         hidden_s...

[View in documentation](modeling_speecht5.py_docs.md)

### `normalize_before`

Occurrences: 1

Context: ...num_frames,)`.         """         if self.config.normalize_before:             spectrogram = (spectrogram - self.me...

[View in documentation](modeling_speecht5.py_docs.md)

### `num_channels`

Occurrences: 1

Context: ...norm = nn.GroupNorm(num_groups=self.out_conv_dim, num_channels=self.out_conv_dim, affine=True)      def forward(...

[View in documentation](modeling_speecht5.py_docs.md)

### `num_conv_pos_embedding_groups`

Occurrences: 1

Context: ...nv_pos_embeddings // 2,             groups=config.num_conv_pos_embedding_groups,         )          weight_norm = nn.utils.weight...

[View in documentation](modeling_speecht5.py_docs.md)

### `num_conv_pos_embeddings`

Occurrences: 5

Context: ...onfig.hidden_size,             kernel_size=config.num_conv_pos_embeddings,             padding=config.num_conv_pos_embeddin...

[View in documentation](modeling_speecht5.py_docs.md)

### `num_embeddings`

Occurrences: 6

Context: ...ing_dim, padding_idx)      def make_weights(self, num_embeddings: int, embedding_dim: int, padding_idx: Optional[i...

[View in documentation](modeling_speecht5.py_docs.md)

### `num_feat_extract_layers`

Occurrences: 2

Context: ...yer(config, layer_id=i + 1) for i in range(config.num_feat_extract_layers - 1)             ]         elif config.feat_extra...

[View in documentation](modeling_speecht5.py_docs.md)

### `num_frames`

Occurrences: 8

Context: ...d) `torch.FloatTensor` of shape                 `(num_frames,)` -- The predicted speech waveform.             ...

[View in documentation](modeling_speecht5.py_docs.md)

### `num_groups`

Occurrences: 1

Context: ...tivation]          self.layer_norm = nn.GroupNorm(num_groups=self.out_conv_dim, num_channels=self.out_conv_dim...

[View in documentation](modeling_speecht5.py_docs.md)

### `num_heads`

Occurrences: 25

Context: ...__(         self,         embed_dim: int,         num_heads: int,         dropout: Optional[float] = 0.0,    ...

[View in documentation](modeling_speecht5.py_docs.md)

### `num_kernels`

Occurrences: 5

Context: ...g):         super().__init__(config)         self.num_kernels = len(config.resblock_kernel_sizes)         self....

[View in documentation](modeling_speecht5.py_docs.md)

### `num_masked`

Occurrences: 1

Context: ...quence_length // mask_length          # make sure num_masked span is also <= input_length - (mask_length - 1) ...

[View in documentation](modeling_speecht5.py_docs.md)

### `num_masked_span`

Occurrences: 11

Context: ...ompute how many spans should be masked"""         num_masked_span = int(mask_prob * input_length / mask_length + ep...

[View in documentation](modeling_speecht5.py_docs.md)

### `num_mel_bins`

Occurrences: 18

Context: ...            nn.Linear(                     config.num_mel_bins if i == 0 else config.speech_decoder_prenet_units...

[View in documentation](modeling_speecht5.py_docs.md)

### `num_pad_remove`

Occurrences: 3

Context: ...eddings):         super().__init__()         self.num_pad_remove = 1 if num_conv_pos_embeddings % 2 == 0 else 0   ...

[View in documentation](modeling_speecht5.py_docs.md)

### `num_positions`

Occurrences: 2

Context: ...eddings of any length."""      def __init__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[i...

[View in documentation](modeling_speecht5.py_docs.md)

### `num_upsamples`

Occurrences: 2

Context: ... = len(config.resblock_kernel_sizes)         self.num_upsamples = len(config.upsample_rates)         self.conv_pr...

[View in documentation](modeling_speecht5.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...t math from typing import Optional, Union  import numpy as np import torch from torch import nn from torc...

[View in documentation](modeling_speecht5.py_docs.md)

### `out_conv_dim`

Occurrences: 13

Context: ...layer_id - 1] if layer_id > 0 else 1         self.out_conv_dim = config.conv_dim[layer_id]          self.conv = ...

[View in documentation](modeling_speecht5.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_speecht5.py_docs.md)

### `output_attentions`

Occurrences: 73

Context: ...tion_bias: Optional[torch.Tensor] = None,         output_attentions: bool = False,         cache_position: Optional[t...

[View in documentation](modeling_speecht5.py_docs.md)

### `output_cross_attentions`

Occurrences: 20

Context: ...0.0,     vocoder: Optional[nn.Module] = None,     output_cross_attentions: bool = False,     return_output_lengths: bool = ...

[View in documentation](modeling_speecht5.py_docs.md)

### `output_dense`

Occurrences: 2

Context: ...rmediate_act_fn = config.hidden_act          self.output_dense = nn.Linear(intermediate_size, config.hidden_size...

[View in documentation](modeling_speecht5.py_docs.md)

### `output_dropout`

Occurrences: 2

Context: ...termediate_size, config.hidden_size)         self.output_dropout = nn.Dropout(config.hidden_dropout)      def forw...

[View in documentation](modeling_speecht5.py_docs.md)

### `output_hidden_states`

Occurrences: 54

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_speecht5.py_docs.md)

### `output_length`

Occurrences: 3

Context: ...    def _make_guided_attention_mask(input_length, output_length, sigma, device):         grid_y, grid_x = torch.m...

[View in documentation](modeling_speecht5.py_docs.md)

### `output_lengths`

Occurrences: 4

Context: ...hs = attention_mask.cumsum(dim=-1)[:, -1]         output_lengths = self._get_feat_extract_output_lengths(non_padde...

[View in documentation](modeling_speecht5.py_docs.md)

### `output_masks`

Occurrences: 11

Context: ...torch.FloatTensor, input_masks: torch.BoolTensor, output_masks: torch.BoolTensor     ) -> torch.Tensor:         ...

[View in documentation](modeling_speecht5.py_docs.md)

### `output_sequence`

Occurrences: 4

Context: ...quence with a mel spectrum that is all zeros.     output_sequence = encoder_last_hidden_state.new_zeros(bsz, 1, mod...

[View in documentation](modeling_speecht5.py_docs.md)

### `output_sequence_length`

Occurrences: 14

Context: ...oatTensor` of shape `(batch_size, layers * heads, output_sequence_length, input_sequence_length)`):                 Batch ...

[View in documentation](modeling_speecht5.py_docs.md)

### `outputs_after_postnet`

Occurrences: 10

Context: ...es.size(0), -1, self.config.num_mel_bins)         outputs_after_postnet = self.postnet(outputs_before_postnet)         lo...

[View in documentation](modeling_speecht5.py_docs.md)

### `outputs_before_postnet`

Occurrences: 9

Context: ...rward(self, hidden_states: torch.Tensor):         outputs_before_postnet = self.feat_out(hidden_states).view(hidden_states...

[View in documentation](modeling_speecht5.py_docs.md)

### `pad_sequence`

Occurrences: 3

Context: ...ectrograms[0] if bsz == 1 else torch.nn.utils.rnn.pad_sequence(spectrograms, batch_first=True)         if vocode...

[View in documentation](modeling_speecht5.py_docs.md)

### `pad_token_id`

Occurrences: 13

Context: ...t def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     S...

[View in documentation](modeling_speecht5.py_docs.md)

### `padding_idx`

Occurrences: 18

Context: ...t__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_speecht5.py_docs.md)

### `padding_mask`

Occurrences: 9

Context: ...       if attention_mask is not None:             padding_mask = attention_mask.ne(1).long()         else:      ...

[View in documentation](modeling_speecht5.py_docs.md)

### `past_key_values`

Occurrences: 74

Context: ..._mask: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache] = None,     ):         if input_...

[View in documentation](modeling_speecht5.py_docs.md)

### `past_key_values_length`

Occurrences: 8

Context: ...()     def forward(self, input_ids: torch.Tensor, past_key_values_length: int = 0):         bsz, seq_len = input_ids.size(...

[View in documentation](modeling_speecht5.py_docs.md)

### `pe_k`

Occurrences: 2

Context: ...        self.max_length = max_length         self.pe_k = torch.nn.Embedding(2 * max_length, dim)      de...

[View in documentation](modeling_speecht5.py_docs.md)

### `pos_conv_embed`

Occurrences: 2

Context: ...sor(config.hidden_size).uniform_())          self.pos_conv_embed = SpeechT5PositionalConvEmbedding(config)        ...

[View in documentation](modeling_speecht5.py_docs.md)

### `pos_seq`

Occurrences: 11

Context: ...         seq_len = hidden_states.shape[1]         pos_seq = torch.arange(0, seq_len).to(device=hidden_state...

[View in documentation](modeling_speecht5.py_docs.md)

### `pos_sinusoidal_embed`

Occurrences: 2

Context: ...echT5PositionalConvEmbedding(config)         self.pos_sinusoidal_embed = SpeechT5SinusoidalPositionalEmbedding(         ...

[View in documentation](modeling_speecht5.py_docs.md)

### `pos_weight`

Occurrences: 1

Context: ...()         self.bce_criterion = BCEWithLogitsLoss(pos_weight=torch.tensor(5.0))          if self.use_guided_at...

[View in documentation](modeling_speecht5.py_docs.md)

### `position_bias`

Occurrences: 12

Context: ...tion_mask: Optional[torch.Tensor] = None,         position_bias: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_speecht5.py_docs.md)

### `position_ids`

Occurrences: 2

Context: ...ken ids. Any padded tokens remain padded.         position_ids = self.create_position_ids_from_input_ids(input_i...

[View in documentation](modeling_speecht5.py_docs.md)

### `positional_conv_embedding`

Occurrences: 2

Context: ... attention_mask=attention_mask         )          positional_conv_embedding = self.pos_conv_embed(hidden_states)         hidd...

[View in documentation](modeling_speecht5.py_docs.md)

### `positional_dropout`

Occurrences: 3

Context: ...echT5ScaledPositionalEncoding(             config.positional_dropout,             config.hidden_size,             conf...

[View in documentation](modeling_speecht5.py_docs.md)

### `positional_sinusoidal_embeddings`

Occurrences: 2

Context: ...torch.long, device=hidden_states.device)          positional_sinusoidal_embeddings = self.pos_sinusoidal_embed(padding_mask)        ...

[View in documentation](modeling_speecht5.py_docs.md)

### `post_init`

Occurrences: 13

Context: ...e weights and apply final processing         self.post_init()      def forward(         self,         hidden_...

[View in documentation](modeling_speecht5.py_docs.md)

### `postnet`

Occurrences: 3

Context: ...um_mel_bins)         outputs_after_postnet = self.postnet(outputs_before_postnet)         logits = self.pro...

[View in documentation](modeling_speecht5.py_docs.md)

### `predicted_ids`

Occurrences: 2

Context: ...e=sampling_rate, return_tensors="pt")         >>> predicted_ids = model.generate(**inputs, max_length=100)       ...

[View in documentation](modeling_speecht5.py_docs.md)

### `prob_out`

Occurrences: 3

Context: ..._mel_bins * config.reduction_factor)         self.prob_out = nn.Linear(config.hidden_size, config.reduction_...

[View in documentation](modeling_speecht5.py_docs.md)

### `proj_shape`

Occurrences: 4

Context: ...values.is_updated[self.layer_idx] = True          proj_shape = (bsz * self.num_heads, -1, self.head_dim)      ...

[View in documentation](modeling_speecht5.py_docs.md)

### `put_along_axis`

Occurrences: 1

Context: ..._length - 1      # scatter indices to mask     np.put_along_axis(spec_aug_mask, spec_aug_mask_idxs, 1, -1)      re...

[View in documentation](modeling_speecht5.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_speecht5.py_docs.md)

### `query_states`

Occurrences: 7

Context: ...n_states.size()          # get query proj         query_states = self.q_proj(hidden_states) * self.scaling      ...

[View in documentation](modeling_speecht5.py_docs.md)

### `reduction_factor`

Occurrences: 18

Context: ...ectrograms_right(     input_values: torch.Tensor, reduction_factor: int = 1, attention_mask: Optional[torch.Tensor] ...

[View in documentation](modeling_speecht5.py_docs.md)

### `register_buffer`

Occurrences: 4

Context: ....dtype, device=self.weights.device)          self.register_buffer("weights", emb_weights, persistent=False)      @s...

[View in documentation](modeling_speecht5.py_docs.md)

### `register_external_parameter`

Occurrences: 2

Context: ...v = self.conv.weight_v             deepspeed.zero.register_external_parameter(self, weight_v)             deepspeed.zero.regist...

[View in documentation](modeling_speecht5.py_docs.md)

### `rel_pos_bias`

Occurrences: 4

Context: ...s, -1, self.head_dim).transpose(0, 1)             rel_pos_bias = torch.matmul(reshape_q, position_bias.transpose...

[View in documentation](modeling_speecht5.py_docs.md)

### `remove_weight_norm`

Occurrences: 8

Context: ...f.convs2:             weight_norm(layer)      def remove_weight_norm(self):         for layer in self.convs1:         ...

[View in documentation](modeling_speecht5.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ...for param in self.parameters():             param.requires_grad = False         self._requires_grad = False      ...

[View in documentation](modeling_speecht5.py_docs.md)

### `res_state`

Occurrences: 3

Context: ...s = self.upsampler[i](hidden_states)              res_state = self.resblocks[i * self.num_kernels](hidden_sta...

[View in documentation](modeling_speecht5.py_docs.md)

### `resblock_dilation_sizes`

Occurrences: 1

Context: ...ation in zip(config.resblock_kernel_sizes, config.resblock_dilation_sizes):                 self.resblocks.append(HifiGanRe...

[View in documentation](modeling_speecht5.py_docs.md)

### `resblock_kernel_sizes`

Occurrences: 2

Context: ...t__(config)         self.num_kernels = len(config.resblock_kernel_sizes)         self.num_upsamples = len(config.upsample...

[View in documentation](modeling_speecht5.py_docs.md)

### `reshape_q`

Occurrences: 2

Context: ...        if position_bias is not None:             reshape_q = query_states.contiguous().view(bsz * self.num_h...

[View in documentation](modeling_speecht5.py_docs.md)

### `result_spectrogram`

Occurrences: 6

Context: ...s = []     past_key_values = None     idx = 0     result_spectrogram = {}      while True:         idx += 1          #...

[View in documentation](modeling_speecht5.py_docs.md)

### `return_dict`

Occurrences: 61

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Bas...

[View in documentation](modeling_speecht5.py_docs.md)

### `return_output_lengths`

Occurrences: 17

Context: ...e,     output_cross_attentions: bool = False,     return_output_lengths: bool = False, ) -> Union[torch.FloatTensor, tupl...

[View in documentation](modeling_speecht5.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...]["audio"]["array"], sampling_rate=sampling_rate, return_tensors="pt")         >>> predicted_ids = model.generate(...

[View in documentation](modeling_speecht5.py_docs.md)

### `rounding_mode`

Occurrences: 1

Context: ...urn torch.div(input_length - kernel_size, stride, rounding_mode="floor") + 1          for kernel_size, stride in ...

[View in documentation](modeling_speecht5.py_docs.md)

### `sampling_rate`

Occurrences: 8

Context: ...     >>> dataset = dataset.sort("id")         >>> sampling_rate = dataset.features["audio"].sampling_rate        ...

[View in documentation](modeling_speecht5.py_docs.md)

### `scale_embedding`

Occurrences: 1

Context: ...d_scale = math.sqrt(config.hidden_size) if config.scale_embedding else 1.0          self.embed_tokens = nn.Embeddin...

[View in documentation](modeling_speecht5.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_speecht5.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...dx=None):         super().__init__()         self.self_attn = SpeechT5Attention(             embed_dim=config...

[View in documentation](modeling_speecht5.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ... = nn.Dropout(config.hidden_dropout)         self.self_attn_layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_speecht5.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_speecht5.py_docs.md)

### `seq_len`

Occurrences: 12

Context: ...r, past_key_values_length: int = 0):         bsz, seq_len = input_ids.size()         # Create the position ...

[View in documentation](modeling_speecht5.py_docs.md)

### `sequence_length`

Occurrences: 45

Context: ...    each batch dimension.     """     batch_size, sequence_length = shape      if mask_length < 1:         raise Va...

[View in documentation](modeling_speecht5.py_docs.md)

### `set_input_embeddings`

Occurrences: 7

Context: ...eturn self.prenet.get_input_embeddings()      def set_input_embeddings(self, value):         self.prenet.set_input_embed...

[View in documentation](modeling_speecht5.py_docs.md)

### `set_output_embeddings`

Occurrences: 3

Context: ...dings=True`.         return self.lm_head      def set_output_embeddings(self, new_embeddings):         self.lm_head = new...

[View in documentation](modeling_speecht5.py_docs.md)

### `set_seed`

Occurrences: 4

Context: ...cessor, SpeechT5ForTextToSpeech, SpeechT5HifiGan, set_seed         >>> import torch          >>> processor =...

[View in documentation](modeling_speecht5.py_docs.md)

### `shift_spectrograms_right`

Occurrences: 3

Context: ...pad_token_id)      return shifted_input_ids   def shift_spectrograms_right(     input_values: torch.Tensor, reduction_factor...

[View in documentation](modeling_speecht5.py_docs.md)

### `shift_tokens_right`

Occurrences: 3

Context: ...opied from transformers.models.bart.modeling_bart.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, p...

[View in documentation](modeling_speecht5.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ...ift input ids one token to the right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifte...

[View in documentation](modeling_speecht5.py_docs.md)

### `shifted_input_values`

Occurrences: 5

Context: ...:, reduction_factor - 1 :: reduction_factor]      shifted_input_values = input_values.new_zeros(input_values.shape)     ...

[View in documentation](modeling_speecht5.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...scription = processor.batch_decode(predicted_ids, skip_special_tokens=True)         >>> transcription[0]         'miste...

[View in documentation](modeling_speecht5.py_docs.md)

### `skip_the_layer`

Occurrences: 7

Context: ...co/papers/1909.11556 for description)             skip_the_layer = False             if self.training:            ...

[View in documentation](modeling_speecht5.py_docs.md)

### `speaker_embedding_dim`

Occurrences: 7

Context: ...     self.speaker_embeds_layer = nn.Linear(config.speaker_embedding_dim + config.hidden_size, config.hidden_size)      de...

[View in documentation](modeling_speecht5.py_docs.md)

### `speaker_embeddings`

Occurrences: 53

Context: ...self,         input_values: torch.Tensor,         speaker_embeddings: Optional[torch.Tensor] = None,     ):         # ...

[View in documentation](modeling_speecht5.py_docs.md)

### `speaker_embeds_layer`

Occurrences: 2

Context: ...nfig.max_speech_positions,         )         self.speaker_embeds_layer = nn.Linear(config.speaker_embedding_dim + config...

[View in documentation](modeling_speecht5.py_docs.md)

### `spec_aug_mask`

Occurrences: 4

Context: ..._size)]     )      # SpecAugment mask to fill     spec_aug_mask = np.zeros((batch_size, sequence_length), dtype=b...

[View in documentation](modeling_speecht5.py_docs.md)

### `spec_aug_mask_idx`

Occurrences: 6

Context: ...th)          # get random indices to mask         spec_aug_mask_idx = np.random.choice(             np.arange(input_l...

[View in documentation](modeling_speecht5.py_docs.md)

### `spec_aug_mask_idxs`

Occurrences: 14

Context: ...os((batch_size, sequence_length), dtype=bool)     spec_aug_mask_idxs = []      max_num_masked_span = compute_num_maske...

[View in documentation](modeling_speecht5.py_docs.md)

### `spectrogram_lengths`

Occurrences: 8

Context: ... include the spectrogram/waveform lengths         spectrogram_lengths = []         for i in range(bsz):             spe...

[View in documentation](modeling_speecht5.py_docs.md)

### `speech_decoder`

Occurrences: 4

Context: ...r = SpeechT5EncoderWithTextPrenet(config)         speech_decoder = SpeechT5DecoderWithSpeechPrenet(config)        ...

[View in documentation](modeling_speecht5.py_docs.md)

### `speech_decoder_postnet`

Occurrences: 7

Context: ...is step in the sequence.         spectrum = model.speech_decoder_postnet.feat_out(last_decoder_output)         spectrum = ...

[View in documentation](modeling_speecht5.py_docs.md)

### `speech_decoder_postnet_dropout`

Occurrences: 1

Context: ... = None          self.dropout = nn.Dropout(config.speech_decoder_postnet_dropout)      def forward(self, hidden_states):         h...

[View in documentation](modeling_speecht5.py_docs.md)

### `speech_decoder_postnet_kernel`

Occurrences: 2

Context: ...     out_conv_dim,             kernel_size=config.speech_decoder_postnet_kernel,             stride=1,             padding=(confi...

[View in documentation](modeling_speecht5.py_docs.md)

### `speech_decoder_postnet_layers`

Occurrences: 3

Context: ...oder_postnet_units          if layer_id == config.speech_decoder_postnet_layers - 1:             out_conv_dim = config.num_mel_bi...

[View in documentation](modeling_speecht5.py_docs.md)

### `speech_decoder_postnet_units`

Occurrences: 2

Context: ...ns         else:             in_conv_dim = config.speech_decoder_postnet_units          if layer_id == config.speech_decoder_pos...

[View in documentation](modeling_speecht5.py_docs.md)

### `speech_decoder_prenet_dropout`

Occurrences: 1

Context: ...lf._consistent_dropout(inputs_embeds, self.config.speech_decoder_prenet_dropout)          inputs_embeds = self.final_layer(inputs...

[View in documentation](modeling_speecht5.py_docs.md)

### `speech_decoder_prenet_layers`

Occurrences: 1

Context: ...          )                 for i in range(config.speech_decoder_prenet_layers)             ]         )          self.final_laye...

[View in documentation](modeling_speecht5.py_docs.md)

### `speech_decoder_prenet_units`

Occurrences: 3

Context: ...        config.num_mel_bins if i == 0 else config.speech_decoder_prenet_units,                     config.speech_decoder_prenet...

[View in documentation](modeling_speecht5.py_docs.md)

### `speech_encoder`

Occurrences: 4

Context: ...ur model's configuration."             )          speech_encoder = SpeechT5EncoderWithSpeechPrenet(config)        ...

[View in documentation](modeling_speecht5.py_docs.md)

### `speech_to_text`

Occurrences: 1

Context: ...hidden_states   # Copied from transformers.models.speech_to_text.modeling_speech_to_text.Speech2TextSinusoidalPosi...

[View in documentation](modeling_speecht5.py_docs.md)

### `src_len`

Occurrences: 12

Context: ...ates = value_states.reshape(*proj_shape)          src_len = key_states.size(1)         attn_weights = torch...

[View in documentation](modeling_speecht5.py_docs.md)

### `src_seq_len`

Occurrences: 2

Context: ...        # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepare_4d_attenti...

[View in documentation](modeling_speecht5.py_docs.md)

### `stop_labels`

Occurrences: 8

Context: ...ask         masks = padding_mask[:, :, 0]         stop_labels = torch.cat([~masks * 1.0, torch.ones(masks.size(...

[View in documentation](modeling_speecht5.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."input_values"     input_modalities = "audio"     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_speecht5.py_docs.md)

### `synced_gpus`

Occurrences: 4

Context: ...as = self.embed_positions(hidden_states)          synced_gpus = is_deepspeed_zero3_enabled() or is_fsdp_managed...

[View in documentation](modeling_speecht5.py_docs.md)

### `target_sequence_length`

Occurrences: 6

Context: ...put_values (`torch.Tensor` of shape `(batch_size, target_sequence_length)`, *optional*):             Depending on which de...

[View in documentation](modeling_speecht5.py_docs.md)

### `text_decoder`

Occurrences: 2

Context: ...= SpeechT5EncoderWithSpeechPrenet(config)         text_decoder = SpeechT5DecoderWithTextPrenet(config)         s...

[View in documentation](modeling_speecht5.py_docs.md)

### `text_decoder_postnet`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"text_decoder_postnet.lm_head.weight": "speecht5.decoder.prenet.embed_t...

[View in documentation](modeling_speecht5.py_docs.md)

### `text_encoder`

Occurrences: 2

Context: ...ur model's configuration."             )          text_encoder = SpeechT5EncoderWithTextPrenet(config)         s...

[View in documentation](modeling_speecht5.py_docs.md)

### `text_target`

Occurrences: 1

Context: ...``python         >>> inputs["labels"] = processor(text_target=dataset[0]["text"], return_tensors="pt").input_id...

[View in documentation](modeling_speecht5.py_docs.md)

### `tgt_len`

Occurrences: 18

Context: ...tion = key_value_states is not None          bsz, tgt_len, _ = hidden_states.size()          # get query pr...

[View in documentation](modeling_speecht5.py_docs.md)

### `tgt_seq_len`

Occurrences: 2

Context: ...ot None:             # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepa...

[View in documentation](modeling_speecht5.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...ll be         # tied to the decoder weights when `tie_word_embeddings=True`.         return self.lm_head      def set_o...

[View in documentation](modeling_speecht5.py_docs.md)

### `torch`

Occurrences: 295

Context: ...import Optional, Union  import numpy as np import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_speecht5.py_docs.md)

### `torch.nn`

Occurrences: 7

Context: ...umpy as np import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, L1Los...

[View in documentation](modeling_speecht5.py_docs.md)

### `transformers`

Occurrences: 17

Context: ...POSITION = 1  # General docstring   # Copied from transformers.models.bart.modeling_bart.shift_tokens_right def ...

[View in documentation](modeling_speecht5.py_docs.md)

### `transformers.models.bart.modeling_bart.shift_tokens_right`

Occurrences: 1

Context: ...POSITION = 1  # General docstring   # Copied from transformers.models.bart.modeling_bart.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, p...

[View in documentation](modeling_speecht5.py_docs.md)

### `transformers.models.speech_to_text.modeling_speech_to_text.Speech2TextSinusoidalPositionalEmbedding`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.speech_to_text.modeling_speech_to_text.Speech2TextSinusoidalPositionalEmbedding with Speech2Text->SpeechT5 class SpeechT5Sinusoid...

[View in documentation](modeling_speecht5.py_docs.md)

### `transformers.models.unispeech.modeling_unispeech.UniSpeechPreTrainedModel._get_feat_extract_output_lengths`

Occurrences: 1

Context: ...         return attention_mask      # Copied from transformers.models.unispeech.modeling_unispeech.UniSpeechPreTrainedModel._get_feat_extract_output_lengths     def _get_feat_extract_output_lengths(self, in...

[View in documentation](modeling_speecht5.py_docs.md)

### `transformers.models.unispeech.modeling_unispeech.UniSpeechPreTrainedModel._get_feature_vector_attention_mask`

Occurrences: 1

Context: ... hidden_states, attention_mask      # Copied from transformers.models.unispeech.modeling_unispeech.UniSpeechPreTrainedModel._get_feature_vector_attention_mask     def _get_feature_vector_attention_mask(self, ...

[View in documentation](modeling_speecht5.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2FeatureEncoder`

Occurrences: 1

Context: ...ove]         return hidden_states   # Copied from transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2FeatureEncoder with Wav2Vec2->SpeechT5 class SpeechT5FeatureEnco...

[View in documentation](modeling_speecht5.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2FeatureProjection`

Occurrences: 1

Context: ...es)          return hidden_states   # Copied from transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2FeatureProjection with Wav2Vec2->SpeechT5 class SpeechT5FeatureProj...

[View in documentation](modeling_speecht5.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2GroupNormConvLayer`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2GroupNormConvLayer with Wav2Vec2->SpeechT5 class SpeechT5GroupNormCo...

[View in documentation](modeling_speecht5.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2LayerNormConvLayer`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2LayerNormConvLayer with Wav2Vec2->SpeechT5 class SpeechT5LayerNormCo...

[View in documentation](modeling_speecht5.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2Model._mask_hidden_states`

Occurrences: 1

Context: ...          return input_lengths      # Copied from transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2Model._mask_hidden_states     def _mask_hidden_states(         self,       ...

[View in documentation](modeling_speecht5.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2NoLayerNormConvLayer`

Occurrences: 1

Context: ... 1, -1)      return spec_aug_mask   # Copied from transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2NoLayerNormConvLayer with Wav2Vec2->SpeechT5 class SpeechT5NoLayerNorm...

[View in documentation](modeling_speecht5.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2PositionalConvEmbedding`

Occurrences: 1

Context: ...ntal_indices.long() + padding_idx   # Copied from transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2PositionalConvEmbedding with Wav2Vec2->SpeechT5 class SpeechT5PositionalC...

[View in documentation](modeling_speecht5.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2SamePadLayer`

Occurrences: 1

Context: ...        return self.pe_k(pos_seq)   # Copied from transformers.models.wav2vec2.modeling_wav2vec2.Wav2Vec2SamePadLayer with Wav2Vec2->SpeechT5 class SpeechT5SamePadLaye...

[View in documentation](modeling_speecht5.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2._compute_mask_indices`

Occurrences: 1

Context: ...fted_input_values, attention_mask   # Copied from transformers.models.wav2vec2.modeling_wav2vec2._compute_mask_indices def _compute_mask_indices(     shape: tuple[int, ...

[View in documentation](modeling_speecht5.py_docs.md)

### `type_as`

Occurrences: 1

Context: ... incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past_key_values_length) * mask         re...

[View in documentation](modeling_speecht5.py_docs.md)

### `typing`

Occurrences: 1

Context: .... """PyTorch SpeechT5 model."""  import math from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_speecht5.py_docs.md)

### `upsample_initial_channel`

Occurrences: 4

Context: ...          config.model_in_dim,             config.upsample_initial_channel,             kernel_size=7,             stride=1,...

[View in documentation](modeling_speecht5.py_docs.md)

### `upsample_kernel_sizes`

Occurrences: 1

Context: ...e) in enumerate(zip(config.upsample_rates, config.upsample_kernel_sizes)):             self.upsampler.append(            ...

[View in documentation](modeling_speecht5.py_docs.md)

### `upsample_rate`

Occurrences: 3

Context: ... self.upsampler = nn.ModuleList()         for i, (upsample_rate, kernel_size) in enumerate(zip(config.upsample_ra...

[View in documentation](modeling_speecht5.py_docs.md)

### `upsample_rates`

Occurrences: 2

Context: ...el_sizes)         self.num_upsamples = len(config.upsample_rates)         self.conv_pre = nn.Conv1d(             c...

[View in documentation](modeling_speecht5.py_docs.md)

### `use_cache`

Occurrences: 41

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = True,         cache_position: O...

[View in documentation](modeling_speecht5.py_docs.md)

### `use_guided_attention_loss`

Occurrences: 5

Context: ...5Config):         super().__init__()         self.use_guided_attention_loss = config.use_guided_attention_loss         self.g...

[View in documentation](modeling_speecht5.py_docs.md)

### `use_return_dict`

Occurrences: 6

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # expand attention_mask         if atten...

[View in documentation](modeling_speecht5.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_speecht5.py_docs.md)

### `value_states`

Occurrences: 11

Context: ... generated id, we can subsequently re-use all key/value_states from cache                     curr_past_key_valu...

[View in documentation](modeling_speecht5.py_docs.md)

### `vocab_size`

Occurrences: 14

Context: ...g         self.embed_tokens = nn.Embedding(config.vocab_size, config.hidden_size, config.pad_token_id)        ...

[View in documentation](modeling_speecht5.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache=True` is incompa...

[View in documentation](modeling_speecht5.py_docs.md)

### `waveform_lengths`

Occurrences: 5

Context: ...    waveforms = vocoder(spectrograms)             waveform_lengths = [int(waveforms.size(1) / max(spectrogram_length...

[View in documentation](modeling_speecht5.py_docs.md)

### `weight_g`

Occurrences: 4

Context: ...r(self.conv, "parametrizations"):                 weight_g = self.conv.parametrizations.weight.original0    ...

[View in documentation](modeling_speecht5.py_docs.md)

### `weight_norm`

Occurrences: 22

Context: ...num_conv_pos_embedding_groups,         )          weight_norm = nn.utils.weight_norm         if hasattr(nn.util...

[View in documentation](modeling_speecht5.py_docs.md)

### `weight_v`

Occurrences: 4

Context: ...parametrizations.weight.original0                 weight_v = self.conv.parametrizations.weight.original1    ...

[View in documentation](modeling_speecht5.py_docs.md)

### `wrapped_decoder`

Occurrences: 7

Context: ... SpeechT5SpeechDecoderPrenet(config)         self.wrapped_decoder = SpeechT5Decoder(config)          # Initialize w...

[View in documentation](modeling_speecht5.py_docs.md)

### `wrapped_encoder`

Occurrences: 6

Context: ... SpeechT5SpeechEncoderPrenet(config)         self.wrapped_encoder = SpeechT5Encoder(config)          # Initialize w...

[View in documentation](modeling_speecht5.py_docs.md)

