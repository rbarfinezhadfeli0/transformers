# Keywords: modeling_fastspeech2_conformer.py

**File**: `src/transformers/models/fastspeech2_conformer/modeling_fastspeech2_conformer.py`
**Keywords extracted**: 314

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_outputs import BaseModelOutput f...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `AutoTokenizer`

Occurrences: 1

Context: ...                  Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...ons import ACT2FN from ...modeling_outputs import BaseModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `ByteTensor`

Occurrences: 2

Context: ...nput sequences.             padding_masks (`torch.ByteTensor` of shape `(batch_size, max_text_length)`, *optio...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `FastPitch`

Occurrences: 3

Context: ...gy, we use token-averaged value introduced in     FastPitch: Parallel Text-to-speech with Pitch Prediction. T...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech`

Occurrences: 6

Context: ...This is the length regulator module described in `FastSpeech: Fast, Robust and Controllable Text to Speech`   ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerAttention`

Occurrences: 4

Context: ...nspose(1, 2)         return hidden_states   class FastSpeech2ConformerAttention(nn.Module):     """     Multi-Head attention laye...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerBatchNormConvLayer`

Occurrences: 2

Context: ...odeling_speecht5.SpeechT5BatchNormConvLayer class FastSpeech2ConformerBatchNormConvLayer(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerConvolutionModule`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class FastSpeech2ConformerConvolutionModule(nn.Module):     def __init__(self, config: FastSp...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerDurationPredictor`

Occurrences: 2

Context: ...(0)] = repeated      return hidden_states   class FastSpeech2ConformerDurationPredictor(nn.Module):     """     Duration predictor module...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerEncoder`

Occurrences: 5

Context: ...out(hidden_states), self.dropout(pos_emb)   class FastSpeech2ConformerEncoder(nn.Module):     """     FastSpeech2ConformerEncod...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerEncoderLayer`

Occurrences: 2

Context: ...     return hidden_states.transpose(1, 2)   class FastSpeech2ConformerEncoderLayer(nn.Module):     def __init__(self, config: FastSp...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerHifiGan`

Occurrences: 6

Context: .....     FastSpeech2ConformerModel,         ...     FastSpeech2ConformerHifiGan,         ... )          >>> tokenizer = FastSpeec...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerLoss`

Occurrences: 2

Context: ... attentions=all_self_attentions         )   class FastSpeech2ConformerLoss(nn.Module):     def __init__(self, config: FastSp...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerModel`

Occurrences: 7

Context: ...string(     custom_intro="""     Output type of [`FastSpeech2ConformerModel`].     """ ) class FastSpeech2ConformerModelOutpu...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerModelOutput`

Occurrences: 5

Context: ...of [`FastSpeech2ConformerModel`].     """ ) class FastSpeech2ConformerModelOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerMultiLayeredConv1d`

Occurrences: 4

Context: ...ard module definition         self.feed_forward = FastSpeech2ConformerMultiLayeredConv1d(config, module_config)          self.macaron_styl...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerPreTrainedModel`

Occurrences: 3

Context: ... pitch_loss + energy_loss   @auto_docstring class FastSpeech2ConformerPreTrainedModel(PreTrainedModel):     config: FastSpeech2Conforme...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerPredictorLayer`

Occurrences: 3

Context: ...layer_idx == 0 else num_chans             layer = FastSpeech2ConformerPredictorLayer(                 input_channels,                 ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerRelPositionalEncoding`

Occurrences: 2

Context: ...spose(-1, 1)         return hidden_states   class FastSpeech2ConformerRelPositionalEncoding(nn.Module):     """     Args:     Relative positi...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerSpeechDecoderPostnet`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class FastSpeech2ConformerSpeechDecoderPostnet(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerVarianceEmbedding`

Occurrences: 3

Context: ...masks, 0.0)          return hidden_states   class FastSpeech2ConformerVarianceEmbedding(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerVariancePredictor`

Occurrences: 3

Context: ...den_states)          return hidden_states   class FastSpeech2ConformerVariancePredictor(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerWithHifiGan`

Occurrences: 5

Context: ...string(     custom_intro="""     Output type of [`FastSpeech2ConformerWithHifiGan`].     """ ) class FastSpeech2ConformerWithHifiGa...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `FastSpeech2ConformerWithHifiGanOutput`

Occurrences: 2

Context: ...astSpeech2ConformerWithHifiGan`].     """ ) class FastSpeech2ConformerWithHifiGanOutput(FastSpeech2ConformerModelOutput):     r"""     lo...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `FloatTensor`

Occurrences: 38

Context: ...delOutput(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labe...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `HiFi`

Occurrences: 1

Context: ...tates   @auto_docstring(     custom_intro="""     HiFi-GAN vocoder.     """ ) # Copied from transformers...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `HifiGanResidualBlock`

Occurrences: 3

Context: ...om transformers.models.speecht5.modeling_speecht5.HifiGanResidualBlock class HifiGanResidualBlock(nn.Module):     def __...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...3 The Espnet authors, IMS Toucan authors, and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...tivation = nn.ReLU()         self.layer_norm = nn.LayerNorm(num_chans)         self.dropout = nn.Dropout(drop...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `LongTensor`

Occurrences: 28

Context: ...ram generation loss.     duration_outputs (`torch.LongTensor` of shape `(batch_size, max_text_length + 1)`, *o...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from .configuration_fast...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `ModuleList`

Occurrences: 8

Context: ...super().__init__()          self.conv_layers = nn.ModuleList()         self.log_domain_offset = 1.0          f...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `Optional`

Occurrences: 44

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn  from ....

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `ParakeetEncoderConfig`

Occurrences: 1

Context: ... module_config is None:             # e.g. using `ParakeetEncoderConfig` in src/transformers/models/parakeet/configuratio...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `PositionalEncoding`

Occurrences: 1

Context: ... module_config):         """         Construct an PositionalEncoding object.         """         super().__init__()   ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ...ort BaseModelOutput from ...modeling_utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and                 [`PreTrainedTokenize...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch FastSpeech2Conformer model."""  import math from ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...   """      if speaking_speed <= 0:         raise ValueError("`speaking_speed` must be greater than 0.")     e...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `__init__`

Occurrences: 34

Context: ...re calculated in linear domain.      """      def __init__(self, config: FastSpeech2ConformerConfig):       ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ..._name = "input_ids"      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `_set_gradient_checkpointing`

Occurrences: 1

Context: ... init.xavier_uniform_(module.pos_bias_v)      def _set_gradient_checkpointing(self, module, value=False):         if isinstance...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...b = self.pos_enc(feature_representation)          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `all_masked_rows`

Occurrences: 2

Context: ...       if attention_mask is not None:             all_masked_rows = torch.all(~attention_mask, dim=-1)             ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `apply_weight_norm`

Occurrences: 3

Context: ...(kernel_size * dilation - dilation) // 2      def apply_weight_norm(self):         weight_norm = nn.utils.weight_norm...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `attention_dim`

Occurrences: 1

Context: ...            Output tensor of shape `(batch, time, attention_dim)`.         """         feature_representation = i...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `attention_dropout_rate`

Occurrences: 1

Context: ...       self.dropout = nn.Dropout(p=module_config["attention_dropout_rate"])          # linear transformation for positiona...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `attention_mask`

Occurrences: 27

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         pos_emb: ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `attention_output`

Occurrences: 3

Context: ...self.self_attn_layer_norm(hidden_states)          attention_output, attention_scores = self.self_attn(             h...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `attention_scores`

Occurrences: 2

Context: ...er_norm(hidden_states)          attention_output, attention_scores = self.self_attn(             hidden_states, atte...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `attn_output`

Occurrences: 6

Context: ...attn_weights = self.dropout(attn_weights)         attn_output = torch.matmul(attn_weights, value_states.transpo...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `attn_weights`

Occurrences: 7

Context: ...asked_fill(attention_mask, min_value)             attn_weights = torch.softmax(scores, dim=-1).masked_fill(atten...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `audio_feature_predictions`

Occurrences: 2

Context: ...et_outputs = (outputs_after_postnet,)             audio_feature_predictions = (                 duration_predictions,        ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `audio_length`

Occurrences: 1

Context: ...eform (`torch.FloatTensor` of shape `(batch_size, audio_length)`):         Speech output as a result of passing ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `auto_docstring`

Occurrences: 10

Context: ...PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from .configuration_fastspeech2_conforme...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel):     config: FastSpeech2ConformerConfig     base_model_prefix = "fastspeech2_conformer"      main_input_name = ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `batch_norm`

Occurrences: 2

Context: ...2,             bias=False,         )         self.batch_norm = nn.BatchNorm1d(out_conv_dim)          if layer_...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `batch_size`

Occurrences: 60

Context: ...  duration_outputs (`torch.LongTensor` of shape `(batch_size, max_text_length + 1)`, *optional*):         Outp...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `bsz_pos`

Occurrences: 2

Context: ...(bsz, -1, self.num_heads, self.head_dim)          bsz_pos = pos_emb.size(0)         pos_encoding = self.lin...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `center_idx`

Occurrences: 3

Context: ...feature_representation * self.input_scale         center_idx = self.pos_enc.size(1) // 2         pos_emb = sel...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `concat_after`

Occurrences: 4

Context: ... = module_config["normalize_before"]         self.concat_after = module_config["concat_after"]         if self.c...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `concat_linear`

Occurrences: 2

Context: ..."]         if self.concat_after:             self.concat_linear = nn.Linear(config.hidden_size + config.hidden_si...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `configuration_parakeet`

Occurrences: 1

Context: ...ncoderConfig` in src/transformers/models/parakeet/configuration_parakeet.py             kernel_size = config.conv_kernel_s...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `conformer_layer`

Occurrences: 2

Context: ... = () if output_attentions else None          for conformer_layer in self.conformer_layers:             if output_h...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `conformer_layers`

Occurrences: 2

Context: ...onalEncoding(config, module_config)          self.conformer_layers = nn.ModuleList(             [FastSpeech2Conforme...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `conv_kernel_size`

Occurrences: 1

Context: ...tion_parakeet.py             kernel_size = config.conv_kernel_size             self.activation = ACT2FN[getattr(conf...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `conv_layer_norm`

Occurrences: 3

Context: ...ionModule(config, module_config)             self.conv_layer_norm = nn.LayerNorm(config.hidden_size)             se...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `conv_layers`

Occurrences: 6

Context: ...Config):         super().__init__()          self.conv_layers = nn.ModuleList()         self.log_domain_offset ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `conv_module`

Occurrences: 3

Context: ...         if self.use_cnn_module:             self.conv_module = FastSpeech2ConformerConvolutionModule(config, m...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `conv_post`

Occurrences: 4

Context: ...dilation, config.leaky_relu_slope))          self.conv_post = nn.Conv1d(channels, 1, kernel_size=7, stride=1,...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `conv_pre`

Occurrences: 4

Context: ...samples = len(config.upsample_rates)         self.conv_pre = nn.Conv1d(             config.model_in_dim,    ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `convolution_bias`

Occurrences: 3

Context: ..., kernel_size=1, stride=1, padding=0, bias=config.convolution_bias         )         self.depthwise_conv = nn.Conv1d...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `custom_intro`

Occurrences: 6

Context: ...ogger(__name__)   @dataclass @auto_docstring(     custom_intro="""     Output type of [`FastSpeech2ConformerMode...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...h.Tensor`: Output tensor of shape `(batch, time1, d_model)`.         """         bsz, q_len, _ = hidden_sta...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...er model."""  import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ... FastSpeech2Conformer model."""  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `decoder_attentions`

Occurrences: 2

Context: ...es: Optional[tuple[torch.FloatTensor]] = None     decoder_attentions: Optional[tuple[torch.FloatTensor]] = None     du...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `decoder_config`

Occurrences: 1

Context: ...oder = FastSpeech2ConformerEncoder(config, config.decoder_config, use_encoder_input_layer=False)          self.spe...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `decoder_hidden_states`

Occurrences: 2

Context: ...ns: Optional[tuple[torch.FloatTensor]] = None     decoder_hidden_states: Optional[tuple[torch.FloatTensor]] = None     de...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `decoder_outputs`

Occurrences: 5

Context: ...en_mask = spectrogram_mask.unsqueeze(-2)          decoder_outputs = self.decoder(             hidden_states,       ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `depthwise_conv`

Occurrences: 2

Context: ...as=config.convolution_bias         )         self.depthwise_conv = nn.Conv1d(             channels,             ch...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `dim_key`

Occurrences: 5

Context: ....__init__()         # We assume d_v always equals dim_key         self.num_heads = module_config["num_atten...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `div_term`

Occurrences: 5

Context: ..., dtype=torch.int64).float().unsqueeze(1)         div_term = torch.exp(             torch.arange(0, self.emb...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `dropout_rate`

Occurrences: 14

Context: ...t__(self, input_channels, num_chans, kernel_size, dropout_rate):         super().__init__()         self.conv = ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `duration_criterion`

Occurrences: 2

Context: ...on = nn.MSELoss(reduction=reduction)         self.duration_criterion = nn.MSELoss(reduction=reduction)         self.lo...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `duration_labels`

Occurrences: 28

Context: ...= None   def length_regulator(encoded_embeddings, duration_labels, speaking_speed=1.0):     """     Length regulato...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `duration_loss`

Occurrences: 4

Context: ..._labels.float() + self.log_domain_offset)         duration_loss = self.duration_criterion(duration_outputs, durat...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `duration_mask`

Occurrences: 16

Context: ...     pitch_labels,         energy_labels,         duration_mask,         spectrogram_mask,     ):         """    ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `duration_outputs`

Occurrences: 10

Context: ...ovided):         Spectrogram generation loss.     duration_outputs (`torch.LongTensor` of shape `(batch_size, max_te...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `duration_predictions`

Occurrences: 7

Context: ...den_states, duration_mask.unsqueeze(-1))          duration_predictions = self.duration_predictor(hidden_states)         ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `duration_predictor`

Occurrences: 2

Context: ...nfig, use_encoder_input_layer=True)          self.duration_predictor = FastSpeech2ConformerDurationPredictor(config)  ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `duration_predictor_channels`

Occurrences: 2

Context: ...predictor_layers):             num_chans = config.duration_predictor_channels             input_channels = config.hidden_size i...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `duration_predictor_dropout_rate`

Occurrences: 1

Context: ...ion_predictor_kernel_size,                 config.duration_predictor_dropout_rate,             )             self.conv_layers.appen...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `duration_predictor_kernel_size`

Occurrences: 1

Context: ...                num_chans,                 config.duration_predictor_kernel_size,                 config.duration_predictor_dropou...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `duration_predictor_layers`

Occurrences: 1

Context: ...fset = 1.0          for layer_idx in range(config.duration_predictor_layers):             num_chans = config.duration_predict...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `duration_weights`

Occurrences: 4

Context: ....size(0) * spectrogram_labels.size(2)             duration_weights = duration_mask.float() / duration_mask.sum(dim=1...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `embed_dim`

Occurrences: 6

Context: ...      """         super().__init__()         self.embed_dim = config.hidden_size         self.input_scale = m...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `embedded_energy_curve`

Occurrences: 4

Context: ...= self.pitch_embed(pitch_predictions)             embedded_energy_curve = self.energy_embed(energy_predictions)          ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `embedded_pitch_curve`

Occurrences: 4

Context: ...        # use prediction in inference             embedded_pitch_curve = self.pitch_embed(pitch_predictions)            ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `embedding_dim`

Occurrences: 5

Context: ...h.Tensor` of shape `(batch_size, max_text_length, embedding_dim)`):             Batch of sequences of char or pho...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `embeddings_expanded`

Occurrences: 2

Context: ...ne and speaker_embedding is not None:             embeddings_expanded = (                 nn.functional.normalize(speak...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `encoded_embedding`

Occurrences: 2

Context: ...hrough the batch and fill in the data     for i, (encoded_embedding, target_duration) in enumerate(zip(encoded_embedd...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `encoded_embeddings`

Occurrences: 6

Context: ...[torch.FloatTensor] = None   def length_regulator(encoded_embeddings, duration_labels, speaking_speed=1.0):     """   ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `encoder_attentions`

Occurrences: 2

Context: ...es: Optional[tuple[torch.FloatTensor]] = None     encoder_attentions: Optional[tuple[torch.FloatTensor]] = None     de...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `encoder_config`

Occurrences: 1

Context: ...oder = FastSpeech2ConformerEncoder(config, config.encoder_config, use_encoder_input_layer=True)          self.dura...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `encoder_hidden_states`

Occurrences: 7

Context: ...den_state: Optional[torch.FloatTensor] = None     encoder_hidden_states: Optional[tuple[torch.FloatTensor]] = None     en...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 2

Context: ...ectrogram: Optional[torch.FloatTensor] = None     encoder_last_hidden_state: Optional[torch.FloatTensor] = None     encoder_h...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `encoder_outputs`

Occurrences: 6

Context: ...ext_masks = attention_mask.unsqueeze(-2)          encoder_outputs = self.encoder(             input_ids,           ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `energy_embed`

Occurrences: 3

Context: ...tinuous energy + FastPitch style avg         self.energy_embed = FastSpeech2ConformerVarianceEmbedding(         ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `energy_embed_dropout`

Occurrences: 1

Context: ...l_size - 1) // 2,             dropout_rate=config.energy_embed_dropout,         )          # The decoder is an encoder  ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `energy_embed_kernel_size`

Occurrences: 2

Context: ...=self.hidden_size,             kernel_size=config.energy_embed_kernel_size,             padding=(config.energy_embed_kernel_...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `energy_labels`

Occurrences: 16

Context: ...   duration_labels,         pitch_labels,         energy_labels,         duration_mask,         spectrogram_mask,...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `energy_loss`

Occurrences: 4

Context: ...se_criterion(pitch_outputs, pitch_labels)         energy_loss = self.mse_criterion(energy_outputs, energy_label...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `energy_outputs`

Occurrences: 10

Context: ...al*):         Outputs of the pitch predictor.     energy_outputs (`torch.FloatTensor` of shape `(batch_size, max_t...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `energy_predictions`

Occurrences: 6

Context: ....stop_gradient_from_energy_predictor:             energy_predictions = self.energy_predictor(hidden_states.detach(), d...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `energy_predictor`

Occurrences: 3

Context: ...nfig.pitch_embed_dropout,         )          self.energy_predictor = FastSpeech2ConformerVariancePredictor(         ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `energy_predictor_channels`

Occurrences: 1

Context: ...gy_predictor_layers,             num_chans=config.energy_predictor_channels,             kernel_size=config.energy_predictor_...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `energy_predictor_dropout`

Occurrences: 1

Context: ...ctor_kernel_size,             dropout_rate=config.energy_predictor_dropout,         )         # continuous energy + FastPitc...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `energy_predictor_kernel_size`

Occurrences: 1

Context: ...redictor_channels,             kernel_size=config.energy_predictor_kernel_size,             dropout_rate=config.energy_predictor...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `energy_predictor_layers`

Occurrences: 1

Context: ...            config,             num_layers=config.energy_predictor_layers,             num_chans=config.energy_predictor_ch...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `expected_size`

Occurrences: 3

Context: ...       if attention_mask is not None:             expected_size = (bsz, 1, q_len)             if attention_mask.s...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `extend_pos_enc`

Occurrences: 3

Context: ...c = None         self.max_len = 5000         self.extend_pos_enc(torch.tensor(0.0).expand(1, self.max_len))      d...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `feat_out`

Occurrences: 2

Context: ...nit__()         self.config = config         self.feat_out = nn.Linear(config.hidden_size, config.num_mel_bi...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `feature_representation`

Occurrences: 8

Context: ...e=x.device, dtype=x.dtype)      def forward(self, feature_representation):         """         Args:             feature_r...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `feed_forward`

Occurrences: 2

Context: ...    # feed-forward module definition         self.feed_forward = FastSpeech2ConformerMultiLayeredConv1d(config, ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `feed_forward_macaron`

Occurrences: 2

Context: ...r         if self.macaron_style:             self.feed_forward_macaron = FastSpeech2ConformerMultiLayeredConv1d(config, ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `ff_layer_norm`

Occurrences: 3

Context: ... = nn.LayerNorm(config.hidden_size)          self.ff_layer_norm = nn.LayerNorm(config.hidden_size)          self....

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `ff_macaron_layer_norm`

Occurrences: 3

Context: ...redConv1d(config, module_config)             self.ff_macaron_layer_norm = nn.LayerNorm(config.hidden_size)             se...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `ff_scale`

Occurrences: 4

Context: ...nn.LayerNorm(config.hidden_size)             self.ff_scale = 0.5         else:             self.ff_scale = 1...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...nn.LayerNorm(config.hidden_size)             self.final_layer_norm = nn.LayerNorm(config.hidden_size)          self....

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `forward`

Occurrences: 28

Context: ...speed=1.0):     """     Length regulator for feed-forward Transformer.      This is the length regulator mo...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `from`

Occurrences: 18

Context: ...Torch FastSpeech2Conformer model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...    >>> tokenizer = FastSpeech2ConformerTokenizer.from_pretrained("espnet/fastspeech2_conformer")         >>> input...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...2ConformerWithHifiGanConfig, )   logger = logging.get_logger(__name__)   @dataclass @auto_docstring(     custo...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `get_padding`

Occurrences: 3

Context: ...ion=dilation[i],                     padding=self.get_padding(kernel_size, dilation[i]),                 )     ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ... FastSpeech2ConformerEncoder):             module.gradient_checkpointing = value   @auto_docstring(     custom_intro="""  ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `has_missing_labels`

Occurrences: 4

Context: ...nput_ids.shape, device=input_ids.device)          has_missing_labels = (             spectrogram_labels is None or dur...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `head_dim`

Occurrences: 7

Context: ...= self.hidden_size // self.num_heads         self.head_dim = self.hidden_size // self.num_heads         self...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...        self.activation = ACT2FN[getattr(config, "hidden_act", "silu")]         else:             kernel_size ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `hidden_channels`

Occurrences: 5

Context: ...ls (`int`): Number of input channels.             hidden_channels (`int`): Number of hidden channels.             k...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `hidden_mask`

Occurrences: 3

Context: ...decoder         if not self.training:             hidden_mask = None         else:             spectrogram_mask...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `hidden_size`

Occurrences: 38

Context: ...ctor_channels             input_channels = config.hidden_size if layer_idx == 0 else num_chans             laye...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `hidden_states`

Occurrences: 212

Context: ... # Create a padded tensor to hold the results     hidden_states = torch.zeros(         (encoded_embeddings.size(0...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `in_channels`

Occurrences: 4

Context: ....Module):     def __init__(         self,         in_channels=1,         out_channels=384,         kernel_size=...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `in_conv_dim`

Occurrences: 3

Context: ...__init__()          if layer_id == 0:             in_conv_dim = config.num_mel_bins         else:             i...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...mport torch from torch import nn  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `input_channels`

Occurrences: 11

Context: ... = config.duration_predictor_channels             input_channels = config.hidden_size if layer_idx == 0 else num_c...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `input_dim`

Occurrences: 5

Context: ...h.Tensor` of shape `(batch_size, max_text_length, input_dim)`):                 Batch of input sequences.    ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `input_ids`

Occurrences: 16

Context: ...one,     ):         """         Args:             input_ids (`torch.LongTensor` of shape `(batch_size, sequen...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `input_len`

Occurrences: 1

Context: ...s             # the length of self.pos_enc is 2 * input_len - 1             if self.pos_enc.size(1) >= x.size...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `input_scale`

Occurrences: 2

Context: ... self.embed_dim = config.hidden_size         self.input_scale = math.sqrt(self.embed_dim)         self.dropout ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `input_tensor`

Occurrences: 2

Context: ...        )      def forward(         self,         input_tensor: torch.LongTensor,         attention_mask: Option...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `is_batched`

Occurrences: 3

Context: ...= (spectrogram - self.mean) / self.scale          is_batched = spectrogram.dim() == 3         if not is_batche...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `kaiming_normal_`

Occurrences: 1

Context: ...f isinstance(module, nn.Conv1d):             init.kaiming_normal_(module.weight)             if module.bias is not ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `kernel_size`

Occurrences: 44

Context: ...n_conv_dim,             out_conv_dim,             kernel_size=config.speech_decoder_postnet_kernel,            ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `key_states`

Occurrences: 2

Context: ...w(bsz, -1, self.num_heads, self.head_dim)         key_states = self.linear_k(hidden_states).view(bsz, -1, self...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `lang_ids`

Occurrences: 8

Context: ...r_ids: Optional[torch.LongTensor] = None,         lang_ids: Optional[torch.LongTensor] = None,         speak...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `language_id_embbedings`

Occurrences: 2

Context: ...ngual_model and lang_ids is not None:             language_id_embbedings = self.language_id_embedding(lang_ids.view(-1))  ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `language_id_embedding`

Occurrences: 2

Context: ...     if self.multilingual_model:             self.language_id_embedding = torch.nn.Embedding(config.num_languages, self.h...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=all_hidden_states, a...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `layer_id`

Occurrences: 4

Context: ...vLayer(nn.Module):     def __init__(self, config, layer_id=0):         super().__init__()          if layer_...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `layer_idx`

Occurrences: 2

Context: ...        self.log_domain_offset = 1.0          for layer_idx in range(config.duration_predictor_layers):      ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...         self.activation = nn.ReLU()         self.layer_norm = nn.LayerNorm(num_chans)         self.dropout = ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...es.size(0), -1, self.config.num_mel_bins)         layer_output = outputs_before_postnet.transpose(1, 2)         ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = conformer_layer(hidden_states, pos_emb, attenti...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `leaky_relu`

Occurrences: 4

Context: ..._states             hidden_states = nn.functional.leaky_relu(hidden_states, self.leaky_relu_slope)            ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `leaky_relu_slope`

Occurrences: 7

Context: ...elf, channels, kernel_size=3, dilation=(1, 3, 5), leaky_relu_slope=0.1):         super().__init__()         self.lea...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `length_dim`

Occurrences: 2

Context: ...    if self.reduction_factor > 1:                 length_dim = spectrogram_mask.shape[1] - spectrogram_mask.sh...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `length_regulator`

Occurrences: 3

Context: ...aveform: Optional[torch.FloatTensor] = None   def length_regulator(encoded_embeddings, duration_labels, speaking_spe...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `linear_k`

Occurrences: 2

Context: ...(self.hidden_size, self.hidden_size)         self.linear_k = nn.Linear(self.hidden_size, self.hidden_size)  ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `linear_out`

Occurrences: 2

Context: ...(self.hidden_size, self.hidden_size)         self.linear_out = nn.Linear(self.hidden_size, self.hidden_size)  ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `linear_pos`

Occurrences: 2

Context: ...ansformation for positional encoding         self.linear_pos = nn.Linear(self.hidden_size, self.hidden_size, b...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `linear_q`

Occurrences: 2

Context: ...= self.hidden_size // self.num_heads         self.linear_q = nn.Linear(self.hidden_size, self.hidden_size)  ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `linear_units`

Occurrences: 1

Context: ...den_size         hidden_channels = module_config["linear_units"]         kernel_size = config.positionwise_conv_...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `linear_v`

Occurrences: 2

Context: ...(self.hidden_size, self.hidden_size)         self.linear_v = nn.Linear(self.hidden_size, self.hidden_size)  ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `log_domain_offset`

Occurrences: 4

Context: ...  self.conv_layers = nn.ModuleList()         self.log_domain_offset = 1.0          for layer_idx in range(config.dura...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `loss_duration_mask`

Occurrences: 2

Context: ...raining:             # calculate loss             loss_duration_mask = ~duration_mask             loss_spectrogram_mas...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `loss_spectrogram_mask`

Occurrences: 2

Context: ...  loss_duration_mask = ~duration_mask             loss_spectrogram_mask = spectrogram_mask.unsqueeze(-1).bool()          ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `macaron_style`

Occurrences: 3

Context: ...ayeredConv1d(config, module_config)          self.macaron_style = config.use_macaron_style_in_conformer         i...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `main_input_name`

Occurrences: 2

Context: ... base_model_prefix = "fastspeech2_conformer"      main_input_name = "input_ids"      @torch.no_grad()     def _init...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `masked_fill`

Occurrences: 5

Context: ...t None:             hidden_states = hidden_states.masked_fill(padding_masks, 0.0)          return hidden_states...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `masked_select`

Occurrences: 13

Context: ...  outputs_before_postnet = outputs_before_postnet.masked_select(spectrogram_mask)             if outputs_after_po...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `math`

Occurrences: 6

Context: ..."""PyTorch FastSpeech2Conformer model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `matrix_ac`

Occurrences: 2

Context: ...       # (batch_size, head, time1, time2)         matrix_ac = torch.matmul(query_with_bias_u, key_states.perm...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `matrix_bd`

Occurrences: 4

Context: ...   # (batch_size, head, time1, 2*time1-1)         matrix_bd = torch.matmul(query_with_bias_v, pos_encoding.pe...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `max_len`

Occurrences: 4

Context: ... 1      # Calculate the maximum length needed     max_len = torch.sum(duration_labels, dim=1).max()      # ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `max_spectrogram_length`

Occurrences: 5

Context: ...er_postnet (`torch.Tensor` of shape `(batch_size, max_spectrogram_length, num_mel_bins)`):                 Batch of output...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `max_text_length`

Occurrences: 22

Context: ...utputs (`torch.LongTensor` of shape `(batch_size, max_text_length + 1)`, *optional*):         Outputs of the durati...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `min_value`

Occurrences: 2

Context: ...k = attention_mask.unsqueeze(1).eq(0)             min_value = float(torch.finfo(scores.dtype).min)           ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `model_config`

Occurrences: 4

Context: ...    self.model = FastSpeech2ConformerModel(config.model_config)         self.vocoder = FastSpeech2ConformerHifiG...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `model_in_dim`

Occurrences: 5

Context: ...    self.conv_pre = nn.Conv1d(             config.model_in_dim,             config.upsample_initial_channel,    ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `model_outputs`

Occurrences: 6

Context: ...el_config.output_hidden_states         )          model_outputs = self.model(             input_ids,             ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_outputs import BaseModelOutput from ...modeling_utils imp...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: .....modeling_outputs import BaseModelOutput from ...modeling_utils import PreTrainedModel from ...utils import Model...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `module_config`

Occurrences: 27

Context: ..._init__(self, config: FastSpeech2ConformerConfig, module_config):         """Construct an FastSpeech2ConformerAtt...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `mse_criterion`

Occurrences: 3

Context: ...ion = nn.L1Loss(reduction=reduction)         self.mse_criterion = nn.MSELoss(reduction=reduction)         self.du...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `multilingual_model`

Occurrences: 3

Context: ...stop_gradient_from_energy_predictor          self.multilingual_model = config.num_languages is not None and config.num...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `multispeaker_model`

Occurrences: 3

Context: ...ig.num_languages, self.hidden_size)          self.multispeaker_model = config.num_speakers is not None and config.num_...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...r"      main_input_name = "input_ids"      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `normalize_before`

Occurrences: 11

Context: ...      self.size = config.hidden_size         self.normalize_before = module_config["normalize_before"]         self....

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ...s dim_key         self.num_heads = module_config["num_attention_heads"]         self.hidden_size = config.hidden_size  ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `num_chans`

Occurrences: 13

Context: ...ge(config.duration_predictor_layers):             num_chans = config.duration_predictor_channels             ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `num_embeddings`

Occurrences: 1

Context: ...       self.embed = nn.Embedding(                 num_embeddings=config.vocab_size, embedding_dim=config.hidden_si...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `num_frames`

Occurrences: 2

Context: ...tched, will be of             shape `(batch_size, num_frames,)`. If un-batched, will be of shape `(num_frames,...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `num_heads`

Occurrences: 9

Context: ... We assume d_v always equals dim_key         self.num_heads = module_config["num_attention_heads"]         se...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `num_kernels`

Occurrences: 5

Context: ...g):         super().__init__(config)         self.num_kernels = len(config.resblock_kernel_sizes)         self....

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `num_languages`

Occurrences: 3

Context: ...edictor          self.multilingual_model = config.num_languages is not None and config.num_languages > 1         ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `num_layers`

Occurrences: 5

Context: ...      config: FastSpeech2ConformerConfig,         num_layers=2,         num_chans=384,         kernel_size=3, ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `num_mel_bins`

Occurrences: 11

Context: ...f layer_id == 0:             in_conv_dim = config.num_mel_bins         else:             in_conv_dim = config.sp...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `num_speakers`

Occurrences: 3

Context: ...n_size)          self.multispeaker_model = config.num_speakers is not None and config.num_speakers > 1         i...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `num_upsamples`

Occurrences: 2

Context: ... = len(config.resblock_kernel_sizes)         self.num_upsamples = len(config.upsample_rates)         self.conv_pr...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `out_channels`

Occurrences: 5

Context: ...t__(         self,         in_channels=1,         out_channels=384,         kernel_size=1,         padding=0,   ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `out_conv_dim`

Occurrences: 4

Context: ...ig.speech_decoder_postnet_layers - 1:             out_conv_dim = config.num_mel_bins         else:             o...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `out_weights`

Occurrences: 3

Context: ...False,             ).transpose(1, 2)              out_weights = spectrogram_mask.float() / spectrogram_mask.sum...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `output_attentions`

Occurrences: 29

Context: ...  pos_emb: Optional[torch.Tensor] = None,         output_attentions: Optional[torch.Tensor] = False,     ) -> tuple[t...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `output_dict`

Occurrences: 4

Context: ...ained("espnet/fastspeech2_conformer")         >>> output_dict = model(input_ids, return_dict=True)         >>> ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `output_hidden_states`

Occurrences: 21

Context: ...   attention_mask: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         output_attentions...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `outputs_after_postnet`

Occurrences: 14

Context: ...       layer_output = layer(layer_output)         outputs_after_postnet = outputs_before_postnet + layer_output.transpose...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `outputs_before_postnet`

Occurrences: 12

Context: ...rward(self, hidden_states: torch.Tensor):         outputs_before_postnet = self.feat_out(hidden_states).view(hidden_states...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `padding_idx`

Occurrences: 3

Context: ...fig.vocab_size, embedding_dim=config.hidden_size, padding_idx=0             )          self.pos_enc = FastSpeec...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `padding_masks`

Occurrences: 5

Context: ...            Batch of input sequences.             padding_masks (`torch.ByteTensor` of shape `(batch_size, max_te...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `pitch_and_energy_masks`

Occurrences: 7

Context: ...energy predictor loss value.          """         pitch_and_energy_masks = duration_mask.unsqueeze(-1)          # apply ma...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `pitch_embed`

Occurrences: 3

Context: ...ntinuous pitch + FastPitch style avg         self.pitch_embed = FastSpeech2ConformerVarianceEmbedding(         ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `pitch_embed_dropout`

Occurrences: 1

Context: ...l_size - 1) // 2,             dropout_rate=config.pitch_embed_dropout,         )          self.energy_predictor = FastS...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `pitch_embed_kernel_size`

Occurrences: 2

Context: ...=self.hidden_size,             kernel_size=config.pitch_embed_kernel_size,             padding=(config.pitch_embed_kernel_s...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `pitch_labels`

Occurrences: 16

Context: ...ctrogram_labels,         duration_labels,         pitch_labels,         energy_labels,         duration_mask,   ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `pitch_loss`

Occurrences: 4

Context: ...terion(duration_outputs, duration_labels)         pitch_loss = self.mse_criterion(pitch_outputs, pitch_labels)...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `pitch_outputs`

Occurrences: 10

Context: ...):         Outputs of the duration predictor.     pitch_outputs (`torch.FloatTensor` of shape `(batch_size, max_t...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `pitch_predictions`

Occurrences: 6

Context: ...f.stop_gradient_from_pitch_predictor:             pitch_predictions = self.pitch_predictor(hidden_states.detach(), du...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `pitch_predictor`

Occurrences: 3

Context: ...2ConformerDurationPredictor(config)          self.pitch_predictor = FastSpeech2ConformerVariancePredictor(         ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `pitch_predictor_channels`

Occurrences: 1

Context: ...ch_predictor_layers,             num_chans=config.pitch_predictor_channels,             kernel_size=config.pitch_predictor_k...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `pitch_predictor_dropout`

Occurrences: 1

Context: ...ctor_kernel_size,             dropout_rate=config.pitch_predictor_dropout,         )         # continuous pitch + FastPitch...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `pitch_predictor_kernel_size`

Occurrences: 1

Context: ...redictor_channels,             kernel_size=config.pitch_predictor_kernel_size,             dropout_rate=config.pitch_predictor_...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `pitch_predictor_layers`

Occurrences: 1

Context: ...            config,             num_layers=config.pitch_predictor_layers,             num_chans=config.pitch_predictor_cha...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `pitch_weights`

Occurrences: 3

Context: ...s).masked_select(duration_mask).sum()             pitch_weights = duration_weights.unsqueeze(-1)             pitc...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `pos_bias_u`

Occurrences: 3

Context: ...ace.co/papers/1901.02860 Section 3.3         self.pos_bias_u = nn.Parameter(torch.Tensor(self.num_heads, self....

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `pos_bias_v`

Occurrences: 3

Context: ...nsor(self.num_heads, self.head_dim))         self.pos_bias_v = nn.Parameter(torch.Tensor(self.num_heads, self....

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `pos_emb`

Occurrences: 12

Context: ...tion_mask: Optional[torch.Tensor] = None,         pos_emb: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `pos_enc`

Occurrences: 16

Context: ...e_config["positional_dropout_rate"])         self.pos_enc = None         self.max_len = 5000         self.e...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `pos_enc_negative`

Occurrences: 6

Context: ... = torch.zeros(x.size(1), self.embed_dim)         pos_enc_negative = torch.zeros(x.size(1), self.embed_dim)         ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `pos_enc_positive`

Occurrences: 6

Context: ...ative relative positions otherwise (i<j).         pos_enc_positive = torch.zeros(x.size(1), self.embed_dim)         ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `pos_encoding`

Occurrences: 2

Context: ...d_dim)          bsz_pos = pos_emb.size(0)         pos_encoding = self.linear_pos(pos_emb).view(bsz_pos, -1, self...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `pos_tensor`

Occurrences: 13

Context: ...m))      def shift_relative_position_tensor(self, pos_tensor):         """         Args:             pos_tenso...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `pos_tensor_padded`

Occurrences: 4

Context: ...os_tensor.device, dtype=pos_tensor.dtype)         pos_tensor_padded = torch.cat([zero_pad, pos_tensor], dim=-1)      ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `positional_dropout_rate`

Occurrences: 1

Context: ...       self.dropout = nn.Dropout(p=module_config["positional_dropout_rate"])         self.pos_enc = None         self.max_l...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `positionwise_conv_kernel_size`

Occurrences: 1

Context: ...nfig["linear_units"]         kernel_size = config.positionwise_conv_kernel_size         self.conv1 = nn.Conv1d(input_channels, hi...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `post_init`

Occurrences: 3

Context: ... = FastSpeech2ConformerLoss(config)          self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `postnet_outputs`

Occurrences: 2

Context: ...       )          if not return_dict:             postnet_outputs = (outputs_after_postnet,)             audio_feat...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `q_len`

Occurrences: 3

Context: ...batch, time1, d_model)`.         """         bsz, q_len, _ = hidden_states.size()         query_states = ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `query_states`

Occurrences: 3

Context: ...     bsz, q_len, _ = hidden_states.size()         query_states = self.linear_q(hidden_states).view(bsz, -1, self...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `query_with_bias_u`

Occurrences: 2

Context: ...     # (batch_size, head, time1, dim_key)         query_with_bias_u = (query_states + self.pos_bias_u).transpose(1, 2...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `query_with_bias_v`

Occurrences: 2

Context: ...     # (batch_size, head, time1, dim_key)         query_with_bias_v = (query_states + self.pos_bias_v).transpose(1, 2...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `reduction_factor`

Occurrences: 5

Context: ...(config.hidden_size, config.num_mel_bins * config.reduction_factor)         self.layers = nn.ModuleList(            ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...kernel_size=7, stride=1, padding=3)          self.register_buffer("mean", torch.zeros(config.model_in_dim))        ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `remove_weight_norm`

Occurrences: 8

Context: ...f.convs2:             weight_norm(layer)      def remove_weight_norm(self):         for layer in self.convs1:         ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...ings, duration_labels)):         repeated = torch.repeat_interleave(encoded_embedding, target_duration, dim=0)       ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `res_state`

Occurrences: 3

Context: ...s = self.upsampler[i](hidden_states)              res_state = self.resblocks[i * self.num_kernels](hidden_sta...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `resblock_dilation_sizes`

Occurrences: 1

Context: ...ation in zip(config.resblock_kernel_sizes, config.resblock_dilation_sizes):                 self.resblocks.append(HifiGanRe...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `resblock_kernel_sizes`

Occurrences: 2

Context: ...t__(config)         self.num_kernels = len(config.resblock_kernel_sizes)         self.num_upsamples = len(config.upsample...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `return_dict`

Occurrences: 22

Context: ...utput_attentions: Optional[bool] = False,         return_dict: Optional[bool] = None,     ):         """       ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...uts = tokenizer("some text to convert to speech", return_tensors="pt")         >>> input_ids = inputs["input_ids"]...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...  # self-attention module definition         self.self_attn = FastSpeech2ConformerAttention(config, module_co...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 3

Context: ... = nn.LayerNorm(config.hidden_size)          self.self_attn_layer_norm = nn.LayerNorm(config.hidden_size)          self....

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `sequence_length`

Occurrences: 12

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):                 Indices of input sequence tok...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `shift_relative_position_tensor`

Occurrences: 2

Context: ...h.Tensor(self.num_heads, self.head_dim))      def shift_relative_position_tensor(self, pos_tensor):         """         Args:     ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `speaker_embed_dim`

Occurrences: 5

Context: ...g.num_speakers, config.hidden_size)          self.speaker_embed_dim = config.speaker_embed_dim         if self.speake...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `speaker_embedding`

Occurrences: 8

Context: ...g_ids: Optional[torch.LongTensor] = None,         speaker_embedding: Optional[torch.FloatTensor] = None,         retu...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `speaker_id_embedding`

Occurrences: 2

Context: ...     if self.multispeaker_model:             self.speaker_id_embedding = torch.nn.Embedding(config.num_speakers, config....

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `speaker_id_embeddings`

Occurrences: 2

Context: ...er_model and speaker_ids is not None:             speaker_id_embeddings = self.speaker_id_embedding(speaker_ids.view(-1))...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `speaker_ids`

Occurrences: 8

Context: ...bels: Optional[torch.FloatTensor] = None,         speaker_ids: Optional[torch.LongTensor] = None,         lang_...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `speaking_speed`

Occurrences: 7

Context: ...th_regulator(encoded_embeddings, duration_labels, speaking_speed=1.0):     """     Length regulator for feed-forwa...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `spectrogram_labels`

Occurrences: 20

Context: ...   pitch_outputs,         energy_outputs,         spectrogram_labels,         duration_labels,         pitch_labels,  ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `spectrogram_mask`

Occurrences: 21

Context: ...    energy_labels,         duration_mask,         spectrogram_mask,     ):         """         Args:             out...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `speech_decoder_postnet`

Occurrences: 2

Context: ...fig, use_encoder_input_layer=False)          self.speech_decoder_postnet = FastSpeech2ConformerSpeechDecoderPostnet(config...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `speech_decoder_postnet_dropout`

Occurrences: 1

Context: ... = None          self.dropout = nn.Dropout(config.speech_decoder_postnet_dropout)      def forward(self, hidden_states):         h...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `speech_decoder_postnet_kernel`

Occurrences: 2

Context: ...     out_conv_dim,             kernel_size=config.speech_decoder_postnet_kernel,             stride=1,             padding=(confi...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `speech_decoder_postnet_layers`

Occurrences: 3

Context: ...oder_postnet_units          if layer_id == config.speech_decoder_postnet_layers - 1:             out_conv_dim = config.num_mel_bi...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `speech_decoder_postnet_units`

Occurrences: 2

Context: ...ns         else:             in_conv_dim = config.speech_decoder_postnet_units          if layer_id == config.speech_decoder_pos...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `stop_gradient_from_energy_predictor`

Occurrences: 3

Context: ...g.stop_gradient_from_pitch_predictor         self.stop_gradient_from_energy_predictor = config.stop_gradient_from_energy_predictor     ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `stop_gradient_from_pitch_predictor`

Occurrences: 3

Context: ...ion_factor = config.reduction_factor         self.stop_gradient_from_pitch_predictor = config.stop_gradient_from_pitch_predictor      ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `target_duration`

Occurrences: 2

Context: ...d fill in the data     for i, (encoded_embedding, target_duration) in enumerate(zip(encoded_embeddings, duration_la...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `text_masks`

Occurrences: 2

Context: ...aining mode.")          # forward encoder         text_masks = attention_mask.unsqueeze(-2)          encoder_o...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `torch`

Occurrences: 156

Context: ...aclass from typing import Optional, Union  import torch from torch import nn  from ... import initializat...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...g()          return hidden_states   # Copied from transformers.models.speecht5.modeling_speecht5.SpeechT5BatchNo...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `transformers.models.speecht5.modeling_speecht5.HifiGanResidualBlock`

Occurrences: 1

Context: ...uts=energy_predictions,         )   # Copied from transformers.models.speecht5.modeling_speecht5.HifiGanResidualBlock class HifiGanResidualBlock(nn.Module):     def __...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `transformers.models.speecht5.modeling_speecht5.SpeechT5BatchNormConvLayer`

Occurrences: 1

Context: ...g()          return hidden_states   # Copied from transformers.models.speecht5.modeling_speecht5.SpeechT5BatchNormConvLayer class FastSpeech2ConformerBatchNormConvLayer(nn.M...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `transformers.models.speecht5.modeling_speecht5.SpeechT5HifiGan`

Occurrences: 1

Context: ..."""     HiFi-GAN vocoder.     """ ) # Copied from transformers.models.speecht5.modeling_speecht5.SpeechT5HifiGan with SpeechT5->FastSpeech2Conformer class FastSpe...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `upsample_initial_channel`

Occurrences: 4

Context: ...          config.model_in_dim,             config.upsample_initial_channel,             kernel_size=7,             stride=1,...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `upsample_kernel_sizes`

Occurrences: 1

Context: ...e) in enumerate(zip(config.upsample_rates, config.upsample_kernel_sizes)):             self.upsampler.append(            ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `upsample_rate`

Occurrences: 3

Context: ... self.upsampler = nn.ModuleList()         for i, (upsample_rate, kernel_size) in enumerate(zip(config.upsample_ra...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `upsample_rates`

Occurrences: 2

Context: ...el_sizes)         self.num_upsamples = len(config.upsample_rates)         self.conv_pre = nn.Conv1d(             c...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `use_cnn_in_conformer`

Occurrences: 1

Context: ...e definition         self.use_cnn_module = config.use_cnn_in_conformer         if self.use_cnn_module:             self....

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `use_cnn_module`

Occurrences: 3

Context: ...     # convolution module definition         self.use_cnn_module = config.use_cnn_in_conformer         if self.use...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `use_encoder_input_layer`

Occurrences: 5

Context: ...on from the `FastSpeech2ConformerConfig`.         use_encoder_input_layer (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `use_macaron_style_in_conformer`

Occurrences: 1

Context: ...dule_config)          self.macaron_style = config.use_macaron_style_in_conformer         if self.macaron_style:             self.f...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `use_masking`

Occurrences: 7

Context: ...ormerConfig):         super().__init__()          use_masking = config.use_masking         use_weighted_masking...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict         output_attentions = output_attentions if ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `use_weighted_masking`

Occurrences: 8

Context: ...         use_masking = config.use_masking         use_weighted_masking = config.use_weighted_masking          if use_mas...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `value_states`

Occurrences: 2

Context: ...w(bsz, -1, self.num_heads, self.head_dim)         value_states = self.linear_v(hidden_states).view(bsz, -1, self...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `view_as`

Occurrences: 1

Context: ...         pos_tensor = pos_tensor_padded[:, :, 1:].view_as(pos_tensor)[:, :, :, : pos_tensor.size(-1) // 2 +...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ....Embedding(                 num_embeddings=config.vocab_size, embedding_dim=config.hidden_size, padding_idx=0 ...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `vocoder_config`

Occurrences: 1

Context: ...self.vocoder = FastSpeech2ConformerHifiGan(config.vocoder_config)          self.config = config          self.post...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `weight_norm`

Occurrences: 15

Context: ...n) // 2      def apply_weight_norm(self):         weight_norm = nn.utils.weight_norm         if hasattr(nn.util...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `x_concat`

Occurrences: 2

Context: ...     )          if self.concat_after:             x_concat = torch.cat((hidden_states, attention_output), di...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `xavier_uniform_`

Occurrences: 2

Context: ... FastSpeech2ConformerAttention):             init.xavier_uniform_(module.pos_bias_u)             init.xavier_unifor...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

### `zero_pad`

Occurrences: 2

Context: ...1, 2*time1-1)): Input tensor.         """         zero_pad = torch.zeros((*pos_tensor.size()[:3], 1), device...

[View in documentation](modeling_fastspeech2_conformer.py_docs.md)

