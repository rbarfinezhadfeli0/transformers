# Keywords: modeling_speech_to_text.py

**File**: `src/transformers/models/speech_to_text/modeling_speech_to_text.py`
**Keywords extracted**: 264

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...port CrossEntropyLoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...q2SeqModelOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 3

Context: ...rray into                 `input_features`, the [`AutoFeatureExtractor`] should be used for extracting the fbank feature...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 2

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,     Seq2SeqLMOutput,     Seq2SeqModelOutput, ) f...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `Cache`

Occurrences: 8

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `Conv1dSubsampler`

Occurrences: 2

Context: ...d_token_id)      return shifted_input_ids   class Conv1dSubsampler(nn.Module):     """     Convolutional subsampler:...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ...activations import ACT2FN from ...cache_...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_speech_to_text.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `FloatTensor`

Occurrences: 15

Context: ..."         Args:             hidden_states (`torch.FloatTensor`): input to the layer of shape `(batch, seq_len, ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...masking_utils import create_bidirectional...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2021 The Fairseq Authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...coder_states + (hidden_states,)             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropout = config.dro...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `LongTensor`

Occurrences: 16

Context: ...extract_output_lengths(self, input_lengths: torch.LongTensor):         """         Computes the output length ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...              Whether or not to return a [`~utils.ModelOutput`] instead of a plain tuple.         """         o...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ....conv_kernel_sizes          self.conv_layers = nn.ModuleList(             nn.Conv1d(                 self.in_c...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `MusicgenAttention`

Occurrences: 1

Context: ...om transformers.models.musicgen.modeling_musicgen.MusicgenAttention with Musicgen->Speech2Text class Speech2TextAtten...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `MusicgenDecoderLayer`

Occurrences: 1

Context: ...om transformers.models.musicgen.modeling_musicgen.MusicgenDecoderLayer.forward     def forward(         self,         hi...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `Optional`

Occurrences: 52

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 6

Context: ...be obtained using [`Speech2TextTokenizer`]. See [`PreTrainedTokenizer.encode`] and                 [`PreTrainedTokenize...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Speech2Text model."""  import math from collectio...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `Speech2TextAttention`

Occurrences: 4

Context: ...usicgenAttention with Musicgen->Speech2Text class Speech2TextAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `Speech2TextConfig`

Occurrences: 11

Context: ...ging, ) from .configuration_speech_to_text import Speech2TextConfig   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `Speech2TextDecoder`

Occurrences: 2

Context: ...ates, attentions=all_attentions         )   class Speech2TextDecoder(Speech2TextPreTrainedModel):     """     Transfor...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `Speech2TextEncoder`

Occurrences: 2

Context: ...-1]).long()         return attention_mask   class Speech2TextEncoder(Speech2TextPreTrainedModel):     """     Transfor...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `Speech2TextEncoderLayer`

Occurrences: 4

Context: ...h MBart->Speech2Text, MBART->SPEECH_TO_TEXT class Speech2TextEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `Speech2TextForConditionalGeneration`

Occurrences: 4

Context: ...d. Can be used for summarization.     """ ) class Speech2TextForConditionalGeneration(Speech2TextPreTrainedModel, GenerationMixin):    ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `Speech2TextModel`

Occurrences: 5

Context: ...oss_attentions,         )   @auto_docstring class Speech2TextModel(Speech2TextPreTrainedModel):     def __init__(sel...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `Speech2TextPreTrainedModel`

Occurrences: 6

Context: ...)          return outputs   @auto_docstring class Speech2TextPreTrainedModel(PreTrainedModel):     config: Speech2TextConfig  ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `Speech2TextProcessor`

Occurrences: 2

Context: ...import torch         >>> from transformers import Speech2TextProcessor, Speech2TextForConditionalGeneration         >>> ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `Speech2TextSinusoidalPositionalEmbedding`

Occurrences: 3

Context: ... B x (C x D)         return hidden_states   class Speech2TextSinusoidalPositionalEmbedding(nn.Module):     """This module produces sinusoida...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `SpeechToText`

Occurrences: 2

Context: ...IDs?](../glossary#decoder-input-ids)              SpeechToText uses the `eos_token_id` as the starting token for...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `SpeechToTextTokenizer`

Occurrences: 2

Context: ...ary.              Indices can be obtained using [`SpeechToTextTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TransformersKwargs,     auto_docstring,     logging, ) from .configu...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import (     TransformersKwargs,   ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...en_id      if pad_token_id is None:         raise ValueError("self.model.config.pad_token_id has to be defined...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `__init__`

Occurrences: 18

Context: ...uggingface.co/papers/1911.08460)     """      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `_get_feat_extract_output_lengths`

Occurrences: 2

Context: ... = False     _supports_flex_attn = False      def _get_feat_extract_output_lengths(self, input_lengths: torch.LongTensor):         "...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `_get_feature_vector_attention_mask`

Occurrences: 3

Context: ...) // 2 + 1          return input_lengths      def _get_feature_vector_attention_mask(self, feature_vector_length, attention_mask):    ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `activation_dropout`

Occurrences: 6

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout         self.fc1 = nn...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `activation_fn`

Occurrences: 4

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `activation_function`

Occurrences: 2

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...=self.training)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...coder_attention_heads,             dropout=config.attention_dropout,             config=config,         )         sel...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...values.is_updated[self.layer_idx] = True          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `attention_mask`

Occurrences: 56

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...rom ...utils import (     TransformersKwargs,     auto_docstring,     logging, ) from .configuration_speech_to_tex...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...eTrainedModel):     config: Speech2TextConfig     base_model_prefix = "model"     main_input_name = "input_features" ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ..._features)          >>> transcription = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]      ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...    input_features (`torch.LongTensor` of shape `(batch_size, sequence_length, feature_size)`):               ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `cache`

Occurrences: 4

Context: ... can subsequently re-use all key/value_layer from cache                     curr_past_key_values = past_k...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `cache_position`

Occurrences: 23

Context: ...utput_attentions: Optional[bool] = False,         cache_position: Optional[torch.Tensor] = None,         # TODO: w...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `cache_utils`

Occurrences: 2

Context: ...pyLoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `clamp_value`

Occurrences: 3

Context: ...hidden_states.dtype == torch.float16:             clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `class`

Occurrences: 11

Context: ...00, pad_token_id)      return shifted_input_ids   class Conv1dSubsampler(nn.Module):     """     Convolut...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...""PyTorch Speech2Text model."""  import math from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `configuration_speech_to_text`

Occurrences: 1

Context: ...sKwargs,     auto_docstring,     logging, ) from .configuration_speech_to_text import Speech2TextConfig   logger = logging.get_l...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `conv_channels`

Occurrences: 1

Context: ...input_channels         self.mid_channels = config.conv_channels         self.out_channels = config.d_model       ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `conv_kernel_sizes`

Occurrences: 1

Context: ...config.d_model         self.kernel_sizes = config.conv_kernel_sizes          self.conv_layers = nn.ModuleList(       ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `conv_layers`

Occurrences: 2

Context: ...el_sizes = config.conv_kernel_sizes          self.conv_layers = nn.ModuleList(             nn.Conv1d(          ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 3

Context: ...port GenerationMixin from ...masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_flash_attent...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: .....masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 2

Context: ...tokens remain padded.         position_ids = self.create_position_ids_from_input_ids(input_ids, self.padding_idx, past_key_values_leng...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `cross_attentions`

Occurrences: 6

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_states = curr_past_key_values.lay...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ...n_states          # Cross-Attention Block         cross_attn_weights = None         if encoder_hidden_states is not No...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...ll key/value_layer from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     The Speech2Text Model with a language mod...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `d_model`

Occurrences: 10

Context: ....conv_channels         self.out_channels = config.d_model         self.kernel_sizes = config.conv_kernel_si...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `datasets`

Occurrences: 2

Context: ...TextModel, AutoFeatureExtractor          >>> from datasets import load_dataset           >>> model = Speech2...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...ts of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(         ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...sk = None          # decoder outputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         d...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...tputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ..._dim=self.embed_dim,             num_heads=config.decoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `decoder_attention_mask`

Occurrences: 7

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.LongTensor] = None,         encod...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `decoder_attentions`

Occurrences: 3

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.decoder_ffn_dim)         self.fc2 = nn.Linear(config.decoder_ffn_...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `decoder_hidden_states`

Occurrences: 3

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `decoder_input_ids`

Occurrences: 22

Context: ...sed, the user can optionally input only the last `decoder_input_ids` (those                 that don't have their pas...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 8

Context: ...or("You cannot specify both decoder_input_ids and decoder_inputs_embeds at the same time")         elif input_ids is not ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states is not None) else None          for idx, decoder_layer in enumerate(self.layers):             # add Laye...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `decoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.decoder_layerdrop         self.padding_idx = config.pad_token_id   ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ..."""     Transformer decoder consisting of *config.decoder_layers* layers. Each layer is a [`Speech2TextDecoderLaye...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `decoder_outputs`

Occurrences: 7

Context: ...s, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `decoder_start_token_id`

Occurrences: 4

Context: ...right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     Shift input ids one token to t...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `dropout_probability`

Occurrences: 4

Context: ...lse             if self.training:                 dropout_probability = torch.rand([])                 if dropout_proba...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `emb_weights`

Occurrences: 4

Context: ... int, padding_idx: Optional[int] = None):         emb_weights = self.get_embedding(num_embeddings, embedding_di...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `embed_dim`

Occurrences: 38

Context: ...paper"""      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: Op...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `embed_pos`

Occurrences: 2

Context: ...torch.long, device=inputs_embeds.device)          embed_pos = self.embed_positions(padding_mask)          hid...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `embed_positions`

Occurrences: 4

Context: ...elf.conv = Conv1dSubsampler(config)          self.embed_positions = Speech2TextSinusoidalPositionalEmbedding(      ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `embed_scale`

Occurrences: 4

Context: ...itions = config.max_source_positions         self.embed_scale = math.sqrt(embed_dim) if config.scale_embedding ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `embed_tokens`

Occurrences: 7

Context: ...  Args:         config: Speech2TextConfig         embed_tokens (nn.Embedding): output embedding     """      _no...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `embedding_dim`

Occurrences: 10

Context: ...h."""      def __init__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[int] = None):        ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ..._dim=self.embed_dim,             num_heads=config.encoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `encoder_attention_mask`

Occurrences: 13

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )   @auto_doc...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ..._norm = nn.LayerNorm(self.embed_dim)         self.encoder_attn = Speech2TextAttention(             self.embed_di...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...      layer_idx=layer_idx,         )         self.encoder_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.fc1 =...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.encoder_ffn_dim)         self.fc2 = nn.Linear(config.encoder_ffn_...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `encoder_hidden_states`

Occurrences: 15

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 3

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ... if output_attentions else None          for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.encoder_layerdrop          embed_dim = config.d_model         self....

[View in documentation](modeling_speech_to_text.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* self attention layers. Each layer is a     [`Spe...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `encoder_outputs`

Occurrences: 20

Context: ..._mask: Optional[torch.LongTensor] = None,         encoder_outputs: Optional[tuple[tuple[torch.FloatTensor]]] = None...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):                 Sequ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ...attention_mask=attention_mask,         )          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...er-input-ids)              SpeechToText uses the `eos_token_id` as the starting token for `decoder_input_ids` ge...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `fairseq`

Occurrences: 1

Context: ...       symbols are ignored. This is modified from fairseq's `utils.make_positions`.          Args:         ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `feature_extractor`

Occurrences: 2

Context: ...facebook/s2t-small-librispeech-asr")          >>> feature_extractor = AutoFeatureExtractor.from_pretrained("facebook/...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `feature_size`

Occurrences: 1

Context: ...ngTensor` of shape `(batch_size, sequence_length, feature_size)`):                 Float values of fbank feature...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `feature_vector_length`

Occurrences: 2

Context: ...     def _get_feature_vector_attention_mask(self, feature_vector_length, attention_mask):         # generate creates 3D a...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...fig.encoder_ffn_dim, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim)      def forward( ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `forward`

Occurrences: 11

Context: ...n enumerate(self.kernel_sizes)         )      def forward(self, input_features):         hidden_states = in...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...ad_dataset           >>> model = Speech2TextModel.from_pretrained("facebook/s2t-small-librispeech-asr")          >>...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...put_features = inputs.input_features          >>> generated_ids = model.generate(inputs=input_features)          ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...         return self.model.get_encoder()      def get_decoder(self):         return self.model.get_decoder()   ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `get_default_dtype`

Occurrences: 1

Context: ...b[padding_idx, :] = 0         return emb.to(torch.get_default_dtype())      @torch.no_grad()     def forward(self, in...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `get_embedding`

Occurrences: 2

Context: ...Optional[int] = None):         emb_weights = self.get_embedding(num_embeddings, embedding_dim, padding_idx)      ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `get_encoder`

Occurrences: 3

Context: ...       self.decoder.embed_tokens = value      def get_encoder(self):         return self.encoder      @auto_doc...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.decoder.embed_tokens  ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._text import Speech2TextConfig   logger = logging.get_logger(__name__)   # Copied from transformers.models.bar...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...norm = nn.LayerNorm(config.d_model)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `half_dim`

Occurrences: 3

Context: ... "Attention Is All You Need".         """         half_dim = embedding_dim // 2         emb = math.log(10000...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         self.config = co...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):                 Sequence of hidde...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `hidden_states`

Occurrences: 107

Context: ...)      def forward(self, input_features):         hidden_states = input_features.transpose(1, 2).contiguous()  # ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `in_channels`

Occurrences: 2

Context: ....num_layers = config.num_conv_layers         self.in_channels = config.input_feat_per_channel * config.input_ch...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `incremental_indices`

Occurrences: 2

Context: ...   mask = input_ids.ne(padding_idx).int()         incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `index_select`

Occurrences: 1

Context: ...m, self.padding_idx)          return self.weights.index_select(0, position_ids.view(-1)).view(bsz, seq_len, -1)....

[View in documentation](modeling_speech_to_text.py_docs.md)

### `input_channels`

Occurrences: 1

Context: ...channels = config.input_feat_per_channel * config.input_channels         self.mid_channels = config.conv_channels ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `input_feat_per_channel`

Occurrences: 1

Context: ...num_conv_layers         self.in_channels = config.input_feat_per_channel * config.input_channels         self.mid_channels...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `input_features`

Occurrences: 18

Context: ...lf.kernel_sizes)         )      def forward(self, input_features):         hidden_states = input_features.transpos...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `input_ids`

Occurrences: 25

Context: ...ng_bart.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_t...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `input_lengths`

Occurrences: 4

Context: ...e      def _get_feat_extract_output_lengths(self, input_lengths: torch.LongTensor):         """         Computes ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...Speech2TextPreTrainedModel, GenerationMixin):     input_modalities = ["audio", "text"]     base_model_prefix = "mode...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `input_shape`

Occurrences: 4

Context: ...)         elif input_ids is not None:             input_shape = input_ids.size()             input_ids = input_...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `inputs_embeds`

Occurrences: 21

Context: ...not None else self.config.use_return_dict         inputs_embeds = self.conv(input_features)         inputs_embeds...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `is_causal`

Occurrences: 4

Context: ...lse,         bias: Optional[bool] = True,         is_causal: Optional[bool] = False,         config: Optional...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `is_cross_attention`

Occurrences: 7

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None          # determi...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `is_decoder`

Occurrences: 5

Context: ...,         dropout: Optional[float] = 0.0,         is_decoder: Optional[bool] = False,         bias: Optional[b...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...es).view(*q_input_shape).transpose(1, 2)          is_updated = False         if past_key_values is not None:  ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...         self.layer_idx = layer_idx          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...s - 1 else self.out_channels * 2,                 kernel_size=k,                 stride=2,                 padd...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `kernel_sizes`

Occurrences: 2

Context: ...  self.out_channels = config.d_model         self.kernel_sizes = config.conv_kernel_sizes          self.conv_lay...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `key_states`

Occurrences: 5

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `key_value_states`

Occurrences: 6

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `kv_cache`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).                  Contains pre-computed hidden-s...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `kv_input_shape`

Occurrences: 3

Context: ...shape = (bsz, tgt_len, -1, self.head_dim)         kv_input_shape = (bsz, src_len, -1, self.head_dim)          # ge...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `last_hidden_state`

Occurrences: 9

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=encoder_states, atte...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `layer_idx`

Occurrences: 14

Context: ...nfig: Optional[Speech2TextConfig] = None,         layer_idx: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `layer_norm`

Occurrences: 4

Context: ... _ in range(config.encoder_layers)])         self.layer_norm = nn.LayerNorm(config.d_model)          self.grad...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `layer_outputs`

Occurrences: 8

Context: ...p = True              if to_drop:                 layer_outputs = (None, None)             else:                 ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 2

Context: ...       >>> ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")          >>> input...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...model_prefix = "model"     _tied_weights_keys = {"lm_head.weight": "model.decoder.embed_tokens.weight"}    ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `lm_logits`

Occurrences: 4

Context: ... cache_position=cache_position,         )         lm_logits = self.lm_head(outputs[0])          loss = None  ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ...eatureExtractor          >>> from datasets import load_dataset           >>> model = Speech2TextModel.from_pretr...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             loss = loss_fct(...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `main_input_name`

Occurrences: 1

Context: ...ch2TextConfig     base_model_prefix = "model"     main_input_name = "input_features"     supports_gradient_checkpoi...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `make_positions`

Occurrences: 1

Context: ...e ignored. This is modified from fairseq's `utils.make_positions`.          Args:             x: torch.Tensor x:  ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `make_weights`

Occurrences: 3

Context: ...      self.padding_idx = padding_idx         self.make_weights(num_positions + self.offset, embedding_dim, paddi...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...in labels by `pad_token_id`     shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)      ret...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_bidirectional_mask, create_causal_m...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `math`

Occurrences: 4

Context: ...License. """PyTorch Speech2Text model."""  import math from collections.abc import Callable from typing ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `max_pos`

Occurrences: 3

Context: ... )          # expand embeddings if needed         max_pos = self.padding_idx + 1 + seq_len         if max_p...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `max_source_positions`

Occurrences: 3

Context: ...lf.padding_idx = config.pad_token_id         self.max_source_positions = config.max_source_positions         self.embed_...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `max_target_positions`

Occurrences: 3

Context: ...lf.padding_idx = config.pad_token_id         self.max_target_positions = config.max_target_positions         self.embed_...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `mid_channels`

Occurrences: 3

Context: ..._per_channel * config.input_channels         self.mid_channels = config.conv_channels         self.out_channels ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `modeling_bart`

Occurrences: 1

Context: ..._name__)   # Copied from transformers.models.bart.modeling_bart.shift_tokens_right def shift_tokens_right(input_i...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...ding_idx   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...te_bidirectional_mask, create_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `modeling_mbart`

Occurrences: 2

Context: ...weights   # Copied from transformers.models.mbart.modeling_mbart.MBartEncoderLayer with MBart->Speech2Text, MBART-...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `modeling_musicgen`

Occurrences: 2

Context: ...ghts   # Copied from transformers.models.musicgen.modeling_musicgen.MusicgenAttention with Musicgen->Speech2Text clas...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `modeling_speech_to_text`

Occurrences: 2

Context: ...e padding behavior, you should read             [`modeling_speech_to_text._prepare_decoder_attention_mask`] and modify to y...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...eq2SeqLMOutput,     Seq2SeqModelOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ... right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifted_input_ids[:, 1:] = i...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...urn emb.to(torch.get_default_dtype())      @torch.no_grad()     def forward(self, input_ids: torch.Tensor, ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `num_conv_layers`

Occurrences: 2

Context: ....config = config         self.num_layers = config.num_conv_layers         self.in_channels = config.input_feat_per_...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `num_embeddings`

Occurrences: 6

Context: ...ing_dim, padding_idx)      def make_weights(self, num_embeddings: int, embedding_dim: int, padding_idx: Optional[i...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ...__(         self,         embed_dim: int,         num_heads: int,         dropout: Optional[float] = 0.0,    ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...nit__()         self.config = config         self.num_layers = config.num_conv_layers         self.in_channels...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `num_positions`

Occurrences: 2

Context: ...eddings of any length."""      def __init__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[i...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `out_channels`

Occurrences: 2

Context: ....mid_channels = config.conv_channels         self.out_channels = config.d_model         self.kernel_sizes = conf...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `output_attentions`

Occurrences: 47

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `output_hidden_states`

Occurrences: 30

Context: ...ask=None,         output_attentions=None,         output_hidden_states=None,         return_dict=None,     ):         r"...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `pad_token_id`

Occurrences: 8

Context: ...t def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     S...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `padding_idx`

Occurrences: 21

Context: ...t__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `padding_mask`

Occurrences: 3

Context: ...puts_embeds.shape[1], attention_mask)             padding_mask = attention_mask.ne(1).long()         else:      ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `past_key_values`

Occurrences: 47

Context: ...ue_states: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `past_key_values_length`

Occurrences: 9

Context: ...()     def forward(self, input_ids: torch.Tensor, past_key_values_length: int = 0):         bsz, seq_len = input_ids.size(...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `position_ids`

Occurrences: 2

Context: ...ken ids. Any padded tokens remain padded.         position_ids = self.create_position_ids_from_input_ids(input_i...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def forward(         self,         input_f...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import (     Transfor...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `q_input_shape`

Occurrences: 2

Context: ...pe[1] if is_cross_attention else tgt_len          q_input_shape = (bsz, tgt_len, -1, self.head_dim)         kv_in...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `query_states`

Occurrences: 2

Context: ... self.head_dim)          # get query proj         query_states = self.q_proj(hidden_states).view(*q_input_shape)...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ....dtype, device=self.weights.device)          self.register_buffer("weights", emb_weights, persistent=False)      @s...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `return_dict`

Occurrences: 30

Context: ...=None,         output_hidden_states=None,         return_dict=None,     ):         r"""         Args:          ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...], sampling_rate=ds[0]["audio"]["sampling_rate"], return_tensors="pt"          ... )          >>> input_features =...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `sampling_rate`

Occurrences: 4

Context: ...ractor(          ...     ds[0]["audio"]["array"], sampling_rate=ds[0]["audio"]["sampling_rate"], return_tensors="...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `scale_embedding`

Occurrences: 2

Context: ...self.embed_scale = math.sqrt(embed_dim) if config.scale_embedding else 1.0          self.conv = Conv1dSubsampler(co...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...    self.embed_dim = config.d_model          self.self_attn = Speech2TextAttention(             embed_dim=sel...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...            config=config,         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropo...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `seq_len`

Occurrences: 6

Context: ...r, past_key_values_length: int = 0):         bsz, seq_len = input_ids.size()         # Create the position ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `sequence_length`

Occurrences: 7

Context: ...atures (`torch.LongTensor` of shape `(batch_size, sequence_length, feature_size)`):                 Float values of...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...        return self.decoder.embed_tokens      def set_input_embeddings(self, value):         self.decoder.embed_tokens =...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `shift_tokens_right`

Occurrences: 3

Context: ...opied from transformers.models.bart.modeling_bart.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, p...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ...ift input ids one token to the right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifte...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...scription = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]         >>> transcription         'miste...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `src_len`

Occurrences: 5

Context: ...  bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_value_states.shape[1] if is_cross_attention...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `subsampled_lengths`

Occurrences: 2

Context: ...ttention_mask = attention_mask[:, :, -1]          subsampled_lengths = self._get_feat_extract_output_lengths(attention...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...model"     main_input_name = "input_features"     supports_gradient_checkpointing = True     # TODO: tests would need a rewrite to ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `target_sequence_length`

Occurrences: 4

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):             Indices of decoder in...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `tgt_len`

Occurrences: 7

Context: ...ne          # determine input shapes         bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `to_drop`

Occurrences: 3

Context: ...co/papers/1909.11556 for description)             to_drop = False             if self.training:            ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `torch`

Occurrences: 94

Context: ...llable from typing import Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss  from ...activations impo...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.bart.modeling_bart.shift_tokens_right def ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `transformers.models.bart.modeling_bart.shift_tokens_right`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.bart.modeling_bart.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, p...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...ntal_indices.long() + padding_idx   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `transformers.models.mbart.modeling_mbart.MBartDecoderLayer`

Occurrences: 1

Context: ...eturn hidden_states, attn_weights   # copied from transformers.models.mbart.modeling_mbart.MBartDecoderLayer with MBart->Speech2Text, MBART->SPEECH_TO_TEXT # ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `transformers.models.mbart.modeling_mbart.MBartEncoderLayer`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.mbart.modeling_mbart.MBartEncoderLayer with MBart->Speech2Text, MBART->SPEECH_TO_TEXT cl...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `transformers.models.musicgen.modeling_musicgen.MusicgenAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.musicgen.modeling_musicgen.MusicgenAttention with Musicgen->Speech2Text class Speech2TextAtten...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `transformers.models.musicgen.modeling_musicgen.MusicgenDecoderLayer.forward`

Occurrences: 1

Context: ...= nn.LayerNorm(self.embed_dim)      # Copied from transformers.models.musicgen.modeling_musicgen.MusicgenDecoderLayer.forward     def forward(         self,         hidden_sta...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `type_as`

Occurrences: 1

Context: ... incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past_key_values_length) * mask         re...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `use_cache`

Occurrences: 25

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = True,         cache_position: O...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict         inputs_embeds = self.conv(input_features)...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `value_layer`

Occurrences: 1

Context: ... generated id, we can subsequently re-use all key/value_layer from cache                     curr_past_key_valu...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `value_states`

Occurrences: 6

Context: ...ey_values.layers[self.layer_idx].keys             value_states = curr_past_key_values.layers[self.layer_idx].val...

[View in documentation](modeling_speech_to_text.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...          self.embed_tokens = nn.Embedding(config.vocab_size, config.d_model, self.padding_idx)          self....

[View in documentation](modeling_speech_to_text.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache = True` is incom...

[View in documentation](modeling_speech_to_text.py_docs.md)

