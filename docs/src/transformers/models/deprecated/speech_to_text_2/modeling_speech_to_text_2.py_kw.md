# Keywords: modeling_speech_to_text_2.py

**File**: `src/transformers/models/deprecated/speech_to_text_2/modeling_speech_to_text_2.py`
**Keywords extracted**: 199

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...nitialization as init from ....activations import ACT2FN from ....cache_utils import Cache from ....modeli...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 2

Context: ...eckpointingLayer from ....modeling_outputs import BaseModelOutputWithPastAndCrossAttentions, CausalLMOutputWithCrossAttentions from ....model...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `Cache`

Occurrences: 4

Context: ...vations import ACT2FN from ....cache_utils import Cache from ....modeling_attn_mask_utils import _prepare...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from .... import initialization as init from ......

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `EncoderDecoderModel`

Occurrences: 2

Context: ...guage model is     used in combination with the [`EncoderDecoderModel`] framework.     """      def __init__(self, conf...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `FloatTensor`

Occurrences: 17

Context: ..."         Args:             hidden_states (`torch.FloatTensor`): input to the layer of shape `(batch, seq_len, ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...al_attention_mask from ....modeling_layers import GradientCheckpointingLayer from ....modeling_outputs import BaseModelOutputW...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2021 The Fairseq Authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `LayerDrop`

Occurrences: 1

Context: ...ayer in enumerate(self.layers):             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...n_dropout          self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)          if config.is_decoder:   ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `LongTensor`

Occurrences: 6

Context: ... r"""         Args:             input_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...              Whether or not to return a [`~utils.ModelOutput`] instead of a plain tuple.         """         o...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ....padding_idx,         )          self.layers = nn.ModuleList([Speech2Text2DecoderLayer(config) for _ in range(...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `Optional`

Occurrences: 28

Context: ...h2Text2 model."""  import math from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ...ithCrossAttentions from ....modeling_utils import PreTrainedModel from ....utils import add_start_docstrings, loggi...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...e obtained using [`Speech2Text2Tokenizer`]. See [`PreTrainedTokenizer.encode`] and                 [`PreTrainedTokenize...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """PyTorch Speech2Text2 model."""  import math from typing i...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `Speech2Text2Attention`

Occurrences: 3

Context: ... incremental_indices.long() + padding_idx   class Speech2Text2Attention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `Speech2Text2Config`

Occurrences: 10

Context: ...rings from .configuration_speech_to_text_2 import Speech2Text2Config   logger = logging.get_logger(__name__)  _CONFIG_...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `Speech2Text2Decoder`

Occurrences: 2

Context: ...d`] method to load the model weights. """   class Speech2Text2Decoder(Speech2Text2PreTrainedModel):     """     Transfo...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `Speech2Text2DecoderLayer`

Occurrences: 3

Context: ...t, attn_weights_reshaped, past_key_values   class Speech2Text2DecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `Speech2Text2DecoderWrapper`

Occurrences: 2

Context: ....",     SPEECH_TO_TEXT_2_START_DOCSTRING, ) class Speech2Text2DecoderWrapper(Speech2Text2PreTrainedModel):     """     This wr...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `Speech2Text2ForCausalLM`

Occurrences: 4

Context: ....",     SPEECH_TO_TEXT_2_START_DOCSTRING, ) class Speech2Text2ForCausalLM(Speech2Text2PreTrainedModel):     _tied_weights_k...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `Speech2Text2PreTrainedModel`

Occurrences: 5

Context: ...esent_key_value,)          return outputs   class Speech2Text2PreTrainedModel(PreTrainedModel):     config: Speech2Text2Config ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `Speech2Text2SinusoidalPositionalEmbedding`

Occurrences: 3

Context: ...DOC = "facebook/s2t-wav2vec2-large-en-de"   class Speech2Text2SinusoidalPositionalEmbedding(nn.Module):     """This module produces sinusoida...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `SpeechEncoderDecoder`

Occurrences: 1

Context: ...oder part of"     " [`EncoderDecoderModel`] and [`SpeechEncoderDecoder`].",     SPEECH_TO_TEXT_2_START_DOCSTRING, ) clas...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `SpeechEncoderDecoderModel`

Occurrences: 2

Context: ...   >>> from transformers import (         ...     SpeechEncoderDecoderModel,         ...     Speech2Text2ForCausalLM,        ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...* num_heads) != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `__init__`

Occurrences: 12

Context: ... positional embeddings of any length."""      def __init__(self, num_positions: int, embedding_dim: int, pad...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module):         super()._init_weights(modu...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `_prepare_4d_attention_mask`

Occurrences: 2

Context: ...rt Cache from ....modeling_attn_mask_utils import _prepare_4d_attention_mask, _prepare_4d_causal_attention_mask from ....model...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `_shape`

Occurrences: 8

Context: ....Linear(embed_dim, embed_dim, bias=bias)      def _shape(self, tensor: torch.Tensor, seq_len: int, bsz: in...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `activation_dropout`

Occurrences: 3

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout          self.self_at...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `add_start_docstrings`

Occurrences: 3

Context: ...tils import PreTrainedModel from ....utils import add_start_docstrings, logging, replace_return_docstrings from .configu...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...e_cache = False          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...coder_attention_heads,             dropout=config.attention_dropout,             is_decoder=True,         )         s...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `attention_mask`

Occurrences: 25

Context: ... past_key_values: Optional[Cache] = None,         attention_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `attn_output`

Occurrences: 14

Context: ... p=self.dropout, training=self.training)          attn_output = torch.bmm(attn_probs, value_states)          if...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `attn_probs`

Occurrences: 2

Context: ...            attn_weights_reshaped = None          attn_probs = nn.functional.dropout(attn_weights, p=self.drop...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `attn_weights`

Occurrences: 14

Context: ...pe)          src_len = key_states.size(1)         attn_weights = torch.bmm(query_states, key_states.transpose(1,...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 4

Context: ...nd have to be reused in the following             attn_weights_reshaped = attn_weights.view(bsz, self.num_heads, tgt_len,...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...TrainedModel):     config: Speech2Text2Config     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `batch_size`

Occurrences: 18

Context: ...         input_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):                 Indices of i...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `bos_token_id`

Occurrences: 1

Context: ...> model.config.decoder_start_token_id = tokenizer.bos_token_id         >>> # pre-process inputs and labels      ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ... init from ....activations import ACT2FN from ....cache_utils import Cache from ....modeling_attn_mask_utils im...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...gs(output_type=CausalLMOutputWithCrossAttentions, config_class=_CONFIG_FOR_DOC)     def forward(         self,  ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 2

Context: ...tokens remain padded.         position_ids = self.create_position_ids_from_input_ids(input_ids, self.padding_idx, past_key_values_leng...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `cross_attention`

Occurrences: 2

Context: ...sz)          if self.is_decoder:             # if cross_attention save Tuple(torch.Tensor, torch.Tensor) of all cro...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `cross_attentions`

Occurrences: 5

Context: ...ates.shape[1]         ):             # reuse k,v, cross_attentions             key_states = past_key_values[0]      ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `cross_attn`

Occurrences: 1

Context: ...          residual = hidden_states              # cross_attn cached key/values tuple is at positions 3,4 of pr...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `cross_attn_past_key_values`

Occurrences: 2

Context: ...itions 3,4 of present_key_value tuple             cross_attn_past_key_values = past_key_values[-2:] if past_key_values is not ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `cross_attn_present_key_value`

Occurrences: 3

Context: ..._states)          # Cross-Attention Block         cross_attn_present_key_value = None         cross_attn_weights = None         ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ...      cross_attn_present_key_value = None         cross_attn_weights = None         if encoder_hidden_states is not No...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `d_model`

Occurrences: 4

Context: ...uper().__init__()         self.embed_dim = config.d_model          self.self_attn = Speech2Text2Attention( ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...ch2Text2Tokenizer,         ... )         >>> from datasets import load_dataset          >>> feature_extracto...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model.decoder(           ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...turn_dict          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model.decoder( ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ..._dim=self.embed_dim,             num_heads=config.decoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `decoder_cached_states`

Occurrences: 1

Context: ...s[:, remove_prefix_length:]         # first step, decoder_cached_states are empty         return {             "input_ids...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.decoder_ffn_dim)         self.fc2 = nn.Linear(config.decoder_ffn_...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `decoder_input_ids`

Occurrences: 8

Context: ...sed, the user can optionally input only the last `decoder_input_ids` (those                 that don't have their pas...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 2

Context: ...or("You cannot specify both decoder_input_ids and decoder_inputs_embeds at the same time")         elif input_ids is not ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...che = () if use_cache else None          for idx, decoder_layer in enumerate(self.layers):             # add Laye...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `decoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.decoder_layerdrop         self.padding_idx = config.pad_token_id   ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ..."""     Transformer decoder consisting of *config.decoder_layers* layers. Each layer is a [`Speech2Text2DecoderLay...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `decoder_start_token_id`

Occurrences: 1

Context: ...= tokenizer.pad_token_id         >>> model.config.decoder_start_token_id = tokenizer.bos_token_id         >>> # pre-proces...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `documentation`

Occurrences: 2

Context: ...ts from [`PreTrainedModel`]. Check the superclass documentation for the generic methods the     library implement...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `dropout_probability`

Occurrences: 2

Context: ...s,)             if self.training:                 dropout_probability = torch.rand([])                 if dropout_proba...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `emb_weights`

Occurrences: 4

Context: ... int, padding_idx: Optional[int] = None):         emb_weights = self.get_embedding(num_embeddings, embedding_di...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `embed_dim`

Occurrences: 29

Context: ...paper"""      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: fl...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `embed_positions`

Occurrences: 2

Context: ..., config.d_model, self.padding_idx)          self.embed_positions = Speech2Text2SinusoidalPositionalEmbedding(     ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `embed_scale`

Occurrences: 2

Context: ...itions = config.max_target_positions         self.embed_scale = math.sqrt(config.d_model) if config.scale_embed...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `embed_size_per_head`

Occurrences: 4

Context: ...  shape `(batch_size, num_heads, sequence_length, embed_size_per_head)`) and 2 additional tensors of                 sh...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `embed_tokens`

Occurrences: 6

Context: ... Args:         config: Speech2Text2Config         embed_tokens (nn.Embedding): output embedding     """      def...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `embedding_dim`

Occurrences: 9

Context: ...h."""      def __init__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[int] = None):        ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `encoder_attention_mask`

Occurrences: 14

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ...)          if config.is_decoder:             self.encoder_attn = Speech2Text2Attention(                 self.emb...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...  is_decoder=True,             )             self.encoder_attn_layer_norm = nn.LayerNorm(self.embed_dim)          self.fc1 ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `encoder_hidden_states`

Occurrences: 15

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `encoder_outputs`

Occurrences: 1

Context: ...  return {             "input_ids": input_ids,  # encoder_outputs is defined. input_ids not needed             "att...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `encoder_sequence_length`

Occurrences: 4

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):                 Sequ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `fairseq`

Occurrences: 1

Context: ...       symbols are ignored. This is modified from fairseq's `utils.make_positions`.          Args:         ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `feature_extractor`

Occurrences: 2

Context: ...>> from datasets import load_dataset          >>> feature_extractor = Wav2Vec2FeatureExtractor()         >>> tokenize...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...fig.decoder_ffn_dim, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim)      def forward( ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `forward`

Occurrences: 7

Context: ...    if hasattr(self, "weights"):             # in forward put the weights on the correct dtype and device o...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...ion. Check out the             [`~PreTrainedModel.from_pretrained`] method to load the model weights. """   class S...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `get_decoder`

Occurrences: 1

Context: ...r):         self.model.decoder = decoder      def get_decoder(self):         return self.model.decoder      @re...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `get_default_dtype`

Occurrences: 1

Context: ...b[padding_idx, :] = 0         return emb.to(torch.get_default_dtype())      @torch.no_grad()     def forward(self, in...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `get_embedding`

Occurrences: 3

Context: ...Optional[int] = None):         emb_weights = self.get_embedding(num_embeddings, embedding_dim, padding_idx)      ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.model.decoder.embed_to...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...xt_2 import Speech2Text2Config   logger = logging.get_logger(__name__)  _CONFIG_FOR_DOC = "Speech2Text2Config"...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ..._ in range(config.decoder_layers)])          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `half_dim`

Occurrences: 3

Context: ... "Attention Is All You Need".         """         half_dim = embedding_dim // 2         emb = math.log(10000...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         self.config = co...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):                 Sequence of hidde...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `hidden_state`

Occurrences: 1

Context: ...rom the config (stored in the class) rather than `hidden_state` because `attn_output` can be         # partition...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `hidden_states`

Occurrences: 57

Context: ...tiguous()      def forward(         self,         hidden_states: torch.Tensor,         key_value_states: Optional...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `incremental_indices`

Occurrences: 2

Context: ...   mask = input_ids.ne(padding_idx).int()         incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `index_select`

Occurrences: 1

Context: ...m, self.padding_idx)          return self.weights.index_select(0, position_ids.view(-1)).view(bsz, seq_len, -1)....

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...orch.nn import CrossEntropyLoss  from .... import initialization as init from ....activations import ACT2FN from ....

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `input_ids`

Occurrences: 35

Context: ...pe())      @torch.no_grad()     def forward(self, input_ids: torch.Tensor, past_key_values_length: int = 0): ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `input_shape`

Occurrences: 5

Context: ...)         elif input_ids is not None:             input_shape = input_ids.size()             input_ids = input_...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `input_values`

Occurrences: 3

Context: ..."], return_tensors="pt"         ... )         >>> input_values = inputs.input_values         >>> decoder_input_i...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `inputs_embeds`

Occurrences: 14

Context: ..._mask=None,         past_key_values=None,         inputs_embeds=None,         use_cache=None,         output_atte...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `is_causal`

Occurrences: 3

Context: ... bool = False,         bias: bool = True,         is_causal: bool = False,         config: Optional[Speech2Te...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `is_cross_attention`

Occurrences: 3

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None          bsz, tgt_...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `is_decoder`

Occurrences: 8

Context: ...heads: int,         dropout: float = 0.0,         is_decoder: bool = False,         bias: bool = True,        ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ...:         config.is_decoder = True         config.is_encoder_decoder = False         super().__init__(config)         ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `k_proj`

Occurrences: 4

Context: ...         self.is_causal = is_causal          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `key_states`

Occurrences: 11

Context: ...        # reuse k,v, cross_attentions             key_states = past_key_values[0]             value_states = p...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `key_value_states`

Occurrences: 9

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=next_c...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `layer_outputs`

Occurrences: 5

Context: ...erdrop:                     continue              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.mod...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `librispeech_asr_dummy`

Occurrences: 1

Context: ...       >>> ds = load_dataset("hf-internal-testing/librispeech_asr_dummy", "clean", split="validation")         >>> inputs...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `lm_head`

Occurrences: 3

Context: ...Text2PreTrainedModel):     _tied_weights_keys = {"lm_head.weight": "model.decoder.embed_tokens.weight"}    ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...r,         ... )         >>> from datasets import load_dataset          >>> feature_extractor = Wav2Vec2FeatureE...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             loss = loss_fct(...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `make_positions`

Occurrences: 1

Context: ...e ignored. This is modified from fairseq's `utils.make_positions`.          Args:             x: torch.Tensor x:  ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `make_weights`

Occurrences: 2

Context: ...m         self.padding_idx = padding_idx      def make_weights(self, num_embeddings: int, embedding_dim: int, pa...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `math`

Occurrences: 3

Context: ...icense. """PyTorch Speech2Text2 model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `max_pos`

Occurrences: 3

Context: ... )          # expand embeddings if needed         max_pos = self.padding_idx + 1 + seq_len         if max_p...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `max_target_positions`

Occurrences: 3

Context: ...lf.padding_idx = config.pad_token_id         self.max_target_positions = config.max_target_positions         self.embed_...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...ACT2FN from ....cache_utils import Cache from ....modeling_attn_mask_utils import _prepare_4d_attention_mask, _prepare_4d_ca...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ..._mask, _prepare_4d_causal_attention_mask from ....modeling_layers import GradientCheckpointingLayer from ....modeli...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...layers import GradientCheckpointingLayer from ....modeling_outputs import BaseModelOutputWithPastAndCrossAttentions,...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...tions, CausalLMOutputWithCrossAttentions from ....modeling_utils import PreTrainedModel from ....utils import add_...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `n_layers`

Occurrences: 2

Context: ...e of `tuple(torch.FloatTensor)` of length `config.n_layers`, with each tuple having 2 tensors of            ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...k is None:             attention_mask = input_ids.new_ones(input_ids.shape)          if past_key_values:    ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `next_cache`

Occurrences: 3

Context: ...   all_hidden_states += (hidden_states,)          next_cache = next_decoder_cache if use_cache else None      ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `next_decoder_cache`

Occurrences: 3

Context: ...oder_hidden_states is not None) else None         next_decoder_cache = () if use_cache else None          for idx, dec...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...urn emb.to(torch.get_default_dtype())      @torch.no_grad()     def forward(self, input_ids: torch.Tensor, ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `num_embeddings`

Occurrences: 6

Context: ...ing_idx = padding_idx      def make_weights(self, num_embeddings: int, embedding_dim: int, padding_idx: Optional[i...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `num_heads`

Occurrences: 24

Context: ...__(         self,         embed_dim: int,         num_heads: int,         dropout: float = 0.0,         is_de...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `num_positions`

Occurrences: 1

Context: ...eddings of any length."""      def __init__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[i...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `output_attentions`

Occurrences: 29

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: bool = False,     ) -> tuple[torch.Tensor, Optio...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `output_hidden_states`

Occurrences: 17

Context: ...che=None,         output_attentions=None,         output_hidden_states=None,         return_dict=None,     ):         r"...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `output_type`

Occurrences: 1

Context: ...elf.model.decoder      @replace_return_docstrings(output_type=CausalLMOutputWithCrossAttentions, config_class=_...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...coder_layerdrop         self.padding_idx = config.pad_token_id         self.max_target_positions = config.max_ta...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `padding_idx`

Occurrences: 19

Context: ...t__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `past_key_values`

Occurrences: 46

Context: ...ue_states: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `past_key_values_length`

Occurrences: 9

Context: ...()     def forward(self, input_ids: torch.Tensor, past_key_values_length: int = 0):         bsz, seq_len = input_ids.size(...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `past_length`

Occurrences: 3

Context: ...s.shape)          if past_key_values:             past_length = past_key_values.get_seq_length()              #...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `position_ids`

Occurrences: 2

Context: ...ken ids. Any padded tokens remain padded.         position_ids = self.create_position_ids_from_input_ids(input_i...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def forward(         self,         input_i...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...ions=outputs.cross_attentions,         )      def prepare_inputs_for_generation(         self, input_ids, past_key_values=None, a...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `present_key_value`

Occurrences: 7

Context: ...# add present self-attn cache to positions 1,2 of present_key_value tuple         hidden_states, self_attn_weights, p...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `proj_shape`

Occurrences: 4

Context: ..._key_values = (key_states, value_states)          proj_shape = (bsz * self.num_heads, -1, self.head_dim)      ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `query_states`

Occurrences: 4

Context: ...n_states.size()          # get query proj         query_states = self.q_proj(hidden_states) * self.scaling      ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `remove_prefix_length`

Occurrences: 3

Context: ...input_ids.shape[1] > past_length:                 remove_prefix_length = past_length             else:                 #...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `replace_return_docstrings`

Occurrences: 2

Context: ...m ....utils import add_start_docstrings, logging, replace_return_docstrings from .configuration_speech_to_text_2 import Speec...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ... = nn.Parameter(emb_weights)         self.weights.requires_grad = False         self.weights.detach_()      @stat...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `return_dict`

Occurrences: 14

Context: ...=None,         output_hidden_states=None,         return_dict=None,     ):         r"""         Args:          ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...], sampling_rate=ds[0]["audio"]["sampling_rate"], return_tensors="pt"         ... )         >>> input_values = inp...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `sampling_rate`

Occurrences: 2

Context: ...tractor(         ...     ds[0]["audio"]["array"], sampling_rate=ds[0]["audio"]["sampling_rate"], return_tensors="...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `scale_embedding`

Occurrences: 1

Context: ...embed_scale = math.sqrt(config.d_model) if config.scale_embedding else 1.0          self.embed_tokens = nn.Embeddin...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `self_attention`

Occurrences: 2

Context: ...key_values is not None:             # reuse k, v, self_attention             key_states = self._shape(self.k_proj(...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...    self.embed_dim = config.d_model          self.self_attn = Speech2Text2Attention(             embed_dim=se...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...dropout = config.activation_dropout          self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)          if config...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `self_attn_past_key_values`

Occurrences: 2

Context: ...ched key/values tuple is at positions 1,2         self_attn_past_key_values = past_key_values[:2] if past_key_values is not N...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...of present_key_value tuple         hidden_states, self_attn_weights, present_key_value = self.self_attn(             ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `seq_len`

Occurrences: 8

Context: ...r, past_key_values_length: int = 0):         bsz, seq_len = input_ids.size()         # Create the position ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `sequence_length`

Occurrences: 13

Context: ..._states.shape[1]`         # is checking that the `sequence_length` of the `past_key_values` is the same as         ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `set_decoder`

Occurrences: 1

Context: ... self.model.decoder.embed_tokens = value      def set_decoder(self, decoder):         self.model.decoder = deco...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.model.decoder.embed_tokens      def set_input_embeddings(self, value):         self.model.decoder.embed_to...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `src_len`

Occurrences: 11

Context: ...ates = value_states.reshape(*proj_shape)          src_len = key_states.size(1)         attn_weights = torch...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `src_seq_len`

Occurrences: 1

Context: ...        # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             encoder_attention_mask = _prepare_4d...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...h2Text2Config     base_model_prefix = "model"     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `tgt_len`

Occurrences: 17

Context: ...tion = key_value_states is not None          bsz, tgt_len, _ = hidden_states.size()          # get query pr...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `tgt_seq_len`

Occurrences: 1

Context: ...ot None:             # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             encoder_attention_mask ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `torch`

Occurrences: 69

Context: ...t math from typing import Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss  from .... import initial...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Example:          ```python         >>> from transformers import (         ...     SpeechEncoderDecoderMode...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `type_as`

Occurrences: 1

Context: ... incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past_key_values_length) * mask         re...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `typing`

Occurrences: 1

Context: ..."PyTorch Speech2Text2 model."""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `use_cache`

Occurrences: 27

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = True,     ):         """       ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # retrieve input_ids and inputs_embeds  ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `v_proj`

Occurrences: 4

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `value_states`

Occurrences: 15

Context: ...      key_states = past_key_values[0]             value_states = past_key_values[1]         elif is_cross_attent...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...          self.embed_tokens = nn.Embedding(config.vocab_size, config.d_model, self.padding_idx)          self....

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache = True` is incom...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

### `with`

Occurrences: 14

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_speech_to_text_2.py_docs.md)

