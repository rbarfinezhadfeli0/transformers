# Keywords: modeling_trocr.py

**File**: `src/transformers/models/trocr/modeling_trocr.py`
**Keywords extracted**: 197

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...port CrossEntropyLoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_trocr.py_docs.md)

### `AutoTokenizer`

Occurrences: 1

Context: ...                  Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_trocr.py_docs.md)

### `BartLearnedPositionalEmbedding`

Occurrences: 1

Context: ...opied from transformers.models.bart.modeling_bart.BartLearnedPositionalEmbedding with Bart->TrOCR class TrOCRLearnedPositionalEmbe...

[View in documentation](modeling_trocr.py_docs.md)

### `BartScaledWordEmbedding`

Occurrences: 1

Context: ...opied from transformers.models.bart.modeling_bart.BartScaledWordEmbedding with Bart->TrOCR class TrOCRScaledWordEmbedding(n...

[View in documentation](modeling_trocr.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 2

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutputWithPastAndCrossAttentions, CausalLMOutputWithCrossAttentions from ...modeli...

[View in documentation](modeling_trocr.py_docs.md)

### `Cache`

Occurrences: 7

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_trocr.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ...activations import ACT2FN from ...cache_...

[View in documentation](modeling_trocr.py_docs.md)

### `DynamicCache`

Occurrences: 4

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_trocr.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_trocr.py_docs.md)

### `EncoderDecoderModel`

Occurrences: 2

Context: ...guage model is     used in combination with the [`EncoderDecoderModel`] framework.     """ ) class TrOCRDecoderWrapper(...

[View in documentation](modeling_trocr.py_docs.md)

### `FloatTensor`

Occurrences: 9

Context: ...      self.register_buffer("_float_tensor", torch.FloatTensor(1))      @staticmethod     def get_embedding(num_...

[View in documentation](modeling_trocr.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import (     _pr...

[View in documentation](modeling_trocr.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ..._attention_mask, ) from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWi...

[View in documentation](modeling_trocr.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2021 The Fairseq Authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_trocr.py_docs.md)

### `Image`

Occurrences: 2

Context: ...  >>> import requests         >>> from PIL import Image          >>> # TrOCR is a decoder model and shoul...

[View in documentation](modeling_trocr.py_docs.md)

### `LayerDrop`

Occurrences: 1

Context: ...ayer in enumerate(self.layers):             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_trocr.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ...n_dropout          self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)          if config.is_decoder:   ...

[View in documentation](modeling_trocr.py_docs.md)

### `LongTensor`

Occurrences: 6

Context: ... r"""         Args:             input_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](modeling_trocr.py_docs.md)

### `ModelOutput`

Occurrences: 1

Context: ...              Whether or not to return a [`~utils.ModelOutput`] instead of a plain tuple.         """         o...

[View in documentation](modeling_trocr.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...ernorm_embedding = None          self.layers = nn.ModuleList([TrOCRDecoderLayer(config, layer_idx=i) for i in ...

[View in documentation](modeling_trocr.py_docs.md)

### `Optional`

Occurrences: 39

Context: ...d on RoBERTa)."""  import math from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_trocr.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...WithCrossAttentions from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_trocr.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and                 [`PreTrainedTokenize...

[View in documentation](modeling_trocr.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch TrOCR decoder model (based on RoBERTa)."""  impor...

[View in documentation](modeling_trocr.py_docs.md)

### `TrOCRAttention`

Occurrences: 3

Context: ... incremental_indices.long() + padding_idx   class TrOCRAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_trocr.py_docs.md)

### `TrOCRConfig`

Occurrences: 7

Context: ...cstring, logging from .configuration_trocr import TrOCRConfig   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_trocr.py_docs.md)

### `TrOCRDecoder`

Occurrences: 2

Context: ..._no_split_modules = ["TrOCRDecoderLayer"]   class TrOCRDecoder(TrOCRPreTrainedModel):     """     Transformer de...

[View in documentation](modeling_trocr.py_docs.md)

### `TrOCRDecoderLayer`

Occurrences: 4

Context: ...return attn_output, attn_weights_reshaped   class TrOCRDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_trocr.py_docs.md)

### `TrOCRDecoderWrapper`

Occurrences: 2

Context: ...`EncoderDecoderModel`] framework.     """ ) class TrOCRDecoderWrapper(TrOCRPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_trocr.py_docs.md)

### `TrOCRForCausalLM`

Occurrences: 4

Context: ...rt of [`EncoderDecoderModel`] and     """ ) class TrOCRForCausalLM(TrOCRPreTrainedModel, GenerationMixin):     _tied...

[View in documentation](modeling_trocr.py_docs.md)

### `TrOCRLearnedPositionalEmbedding`

Occurrences: 2

Context: ...LearnedPositionalEmbedding with Bart->TrOCR class TrOCRLearnedPositionalEmbedding(nn.Embedding):     """     This module learns pos...

[View in documentation](modeling_trocr.py_docs.md)

### `TrOCRPreTrainedModel`

Occurrences: 5

Context: ...)          return outputs   @auto_docstring class TrOCRPreTrainedModel(PreTrainedModel):     config: TrOCRConfig     bas...

[View in documentation](modeling_trocr.py_docs.md)

### `TrOCRScaledWordEmbedding`

Occurrences: 2

Context: ...rt.BartScaledWordEmbedding with Bart->TrOCR class TrOCRScaledWordEmbedding(nn.Embedding):     """     This module overrides ...

[View in documentation](modeling_trocr.py_docs.md)

### `TrOCRSinusoidalPositionalEmbedding`

Occurrences: 2

Context: ...r().forward(input_ids) * self.embed_scale   class TrOCRSinusoidalPositionalEmbedding(nn.Module):     """This module produces sinusoida...

[View in documentation](modeling_trocr.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...* num_heads == self.embed_dim):             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_trocr.py_docs.md)

### `VisionEncoderDecoderModel`

Occurrences: 5

Context: ...Config,         ...     ViTModel,         ...     VisionEncoderDecoderModel,         ... )         >>> import requests       ...

[View in documentation](modeling_trocr.py_docs.md)

### `__init__`

Occurrences: 16

Context: ...ings up to a fixed maximum size.     """      def __init__(self, num_embeddings: int, embedding_dim: int):  ...

[View in documentation](modeling_trocr.py_docs.md)

### `activation_dropout`

Occurrences: 3

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout          self.self_at...

[View in documentation](modeling_trocr.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_trocr.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_trocr.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modeling_trocr.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...]             )          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_trocr.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_trocr.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...coder_attention_heads,             dropout=config.attention_dropout,             is_decoder=True,             layer_i...

[View in documentation](modeling_trocr.py_docs.md)

### `attention_mask`

Occurrences: 18

Context: ... past_key_values: Optional[Cache] = None,         attention_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_trocr.py_docs.md)

### `attn_output`

Occurrences: 13

Context: ... p=self.dropout, training=self.training)          attn_output = torch.bmm(attn_probs, value_states)          if...

[View in documentation](modeling_trocr.py_docs.md)

### `attn_probs`

Occurrences: 2

Context: ...            attn_weights_reshaped = None          attn_probs = nn.functional.dropout(attn_weights, p=self.drop...

[View in documentation](modeling_trocr.py_docs.md)

### `attn_weights`

Occurrences: 14

Context: ...pe)          src_len = key_states.size(1)         attn_weights = torch.bmm(query_states, key_states.transpose(1,...

[View in documentation](modeling_trocr.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 4

Context: ...nd have to be reused in the following             attn_weights_reshaped = attn_weights.view(bsz, self.num_heads, tgt_len,...

[View in documentation](modeling_trocr.py_docs.md)

### `auto_docstring`

Occurrences: 5

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_trocr import TrOCRCo...

[View in documentation](modeling_trocr.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: TrOCRConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_trocr.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...el_values)         >>> generated_text = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]      ...

[View in documentation](modeling_trocr.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...         input_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):                 Indices of i...

[View in documentation](modeling_trocr.py_docs.md)

### `cache`

Occurrences: 3

Context: ...can subsequently re-use all key/value_states from cache                     curr_past_key_values = past_k...

[View in documentation](modeling_trocr.py_docs.md)

### `cache_position`

Occurrences: 16

Context: ...utput_attentions: Optional[bool] = False,         cache_position: Optional[torch.Tensor] = None,     ) -> tuple[to...

[View in documentation](modeling_trocr.py_docs.md)

### `cache_utils`

Occurrences: 2

Context: ...pyLoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_trocr.py_docs.md)

### `configuration_trocr`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_trocr import TrOCRConfig   logger = logging.get_logger(...

[View in documentation](modeling_trocr.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 2

Context: ...tokens remain padded.         position_ids = self.create_position_ids_from_input_ids(input_ids, self.padding_idx, past_key_values_leng...

[View in documentation](modeling_trocr.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_trocr.py_docs.md)

### `cross_attention_hidden_size`

Occurrences: 2

Context: ...oder_attention_heads,                 kdim=config.cross_attention_hidden_size,                 vdim=config.cross_attention_hidd...

[View in documentation](modeling_trocr.py_docs.md)

### `cross_attentions`

Occurrences: 4

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_states = curr_past_key_values.lay...

[View in documentation](modeling_trocr.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ..._states)          # Cross-Attention Block         cross_attn_weights = None         if encoder_hidden_states is not No...

[View in documentation](modeling_trocr.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...l key/value_states from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_trocr.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_trocr.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ross_attentions,         )   @auto_docstring(     custom_intro="""     The TrOCR Model with a language modeling ...

[View in documentation](modeling_trocr.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model.decoder(           ...

[View in documentation](modeling_trocr.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...turn_dict          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outpu...

[View in documentation](modeling_trocr.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.model.decoder( ...

[View in documentation](modeling_trocr.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ..._dim=self.embed_dim,             num_heads=config.decoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_trocr.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.decoder_ffn_dim)         self.fc2 = nn.Linear(config.decoder_ffn_...

[View in documentation](modeling_trocr.py_docs.md)

### `decoder_input_ids`

Occurrences: 4

Context: ...sed, the user can optionally input only the last `decoder_input_ids` (those                 that don't have their pas...

[View in documentation](modeling_trocr.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 2

Context: ...or("You cannot specify both decoder_input_ids and decoder_inputs_embeds at the same time")         elif input_ids is not ...

[View in documentation](modeling_trocr.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states is not None) else None          for idx, decoder_layer in enumerate(self.layers):             # add Laye...

[View in documentation](modeling_trocr.py_docs.md)

### `decoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.decoder_layerdrop         self.padding_idx = config.pad_token_id   ...

[View in documentation](modeling_trocr.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ..."""     Transformer decoder consisting of *config.decoder_layers* layers. Each layer is a [`TrOCRDecoderLayer`]   ...

[View in documentation](modeling_trocr.py_docs.md)

### `decoder_start_token_id`

Occurrences: 1

Context: ...          >>> # training         >>> model.config.decoder_start_token_id = processor.tokenizer.eos_token_id         >>> mo...

[View in documentation](modeling_trocr.py_docs.md)

### `dropout_probability`

Occurrences: 2

Context: ...s,)             if self.training:                 dropout_probability = torch.rand([])                 if dropout_proba...

[View in documentation](modeling_trocr.py_docs.md)

### `embed_dim`

Occurrences: 30

Context: ...f __init__(         self,         config,         embed_dim: int,         num_heads: int,         kdim: Optio...

[View in documentation](modeling_trocr.py_docs.md)

### `embed_pos`

Occurrences: 3

Context: ...nfig.use_learned_position_embeddings:             embed_pos = self.embed_positions(input, past_key_values_len...

[View in documentation](modeling_trocr.py_docs.md)

### `embed_positions`

Occurrences: 4

Context: ...use_learned_position_embeddings:             self.embed_positions = TrOCRLearnedPositionalEmbedding(config.max_posi...

[View in documentation](modeling_trocr.py_docs.md)

### `embed_scale`

Occurrences: 7

Context: ...dings: int, embedding_dim: int, padding_idx: int, embed_scale: Optional[float] = 1.0):         super().__init__...

[View in documentation](modeling_trocr.py_docs.md)

### `embed_tokens`

Occurrences: 5

Context: ... if config.scale_embedding else 1.0          self.embed_tokens = TrOCRScaledWordEmbedding(             config.vo...

[View in documentation](modeling_trocr.py_docs.md)

### `embedding_dim`

Occurrences: 12

Context: ... """      def __init__(self, num_embeddings: int, embedding_dim: int):         # TrOCR is set up so that if paddi...

[View in documentation](modeling_trocr.py_docs.md)

### `encoder_attention_mask`

Occurrences: 13

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_trocr.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ...)          if config.is_decoder:             self.encoder_attn = TrOCRAttention(                 config,        ...

[View in documentation](modeling_trocr.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...yer_idx=layer_idx,             )             self.encoder_attn_layer_norm = nn.LayerNorm(self.embed_dim)          self.fc1 ...

[View in documentation](modeling_trocr.py_docs.md)

### `encoder_hidden_states`

Occurrences: 14

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modeling_trocr.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):                 Sequ...

[View in documentation](modeling_trocr.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...nfig.decoder_start_token_id = processor.tokenizer.eos_token_id         >>> model.config.pad_token_id = processor...

[View in documentation](modeling_trocr.py_docs.md)

### `fairseq`

Occurrences: 1

Context: ...       symbols are ignored. This is modified from fairseq's `utils.make_positions`.         """         # T...

[View in documentation](modeling_trocr.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...fig.decoder_ffn_dim, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim)      def forward( ...

[View in documentation](modeling_trocr.py_docs.md)

### `forward`

Occurrences: 11

Context: ...embeddings + self.offset, embedding_dim)      def forward(         self, input_ids: torch.Tensor, past_key_...

[View in documentation](modeling_trocr.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...oderModel`         >>> processor = TrOCRProcessor.from_pretrained("microsoft/trocr-base-handwritten")         >>> m...

[View in documentation](modeling_trocr.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...        5.30          >>> # inference         >>> generated_ids = model.generate(pixel_values)         >>> genera...

[View in documentation](modeling_trocr.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...ed_ids = model.generate(pixel_values)         >>> generated_text = processor.batch_decode(generated_ids, skip_spec...

[View in documentation](modeling_trocr.py_docs.md)

### `get_decoder`

Occurrences: 1

Context: ...r):         self.model.decoder = decoder      def get_decoder(self):         return self.model.decoder      @au...

[View in documentation](modeling_trocr.py_docs.md)

### `get_default_dtype`

Occurrences: 1

Context: ...[padding_idx, :] = 0          return emb.to(torch.get_default_dtype())      @torch.no_grad()     def forward(self, in...

[View in documentation](modeling_trocr.py_docs.md)

### `get_embedding`

Occurrences: 3

Context: ...ing_idx = padding_idx         self.weights = self.get_embedding(num_positions, embedding_dim, padding_idx)       ...

[View in documentation](modeling_trocr.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.model.decoder.embed_to...

[View in documentation](modeling_trocr.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ation_trocr import TrOCRConfig   logger = logging.get_logger(__name__)   # Copied from transformers.models.bar...

[View in documentation](modeling_trocr.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ... self.model.decoder.embed_tokens = value      def get_output_embeddings(self):         return self.output_projection     ...

[View in documentation](modeling_trocr.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_trocr.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...i in range(config.decoder_layers)])          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_trocr.py_docs.md)

### `half_dim`

Occurrences: 3

Context: ... "Attention Is All You Need".         """         half_dim = embedding_dim // 2         emb = math.log(10000...

[View in documentation](modeling_trocr.py_docs.md)

### `head_dim`

Occurrences: 10

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         if not (self.hea...

[View in documentation](modeling_trocr.py_docs.md)

### `hidden_size`

Occurrences: 9

Context: ...uper().__init__()         self.embed_dim = config.hidden_size          self.self_attn = TrOCRAttention(        ...

[View in documentation](modeling_trocr.py_docs.md)

### `hidden_states`

Occurrences: 55

Context: ...ias=bias)      def forward(         self,         hidden_states: torch.Tensor,         key_value_states: Optional...

[View in documentation](modeling_trocr.py_docs.md)

### `incremental_indices`

Occurrences: 2

Context: ...   mask = input_ids.ne(padding_idx).int()         incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past...

[View in documentation](modeling_trocr.py_docs.md)

### `index_select`

Occurrences: 1

Context: ....to(self._float_tensor)          x = self.weights.index_select(0, position_ids.view(-1)).view(bsz, seq_len, -1)....

[View in documentation](modeling_trocr.py_docs.md)

### `input_ids`

Occurrences: 29

Context: ...t, embedding_dim)      def forward(         self, input_ids: torch.Tensor, past_key_values_length: int = 0, p...

[View in documentation](modeling_trocr.py_docs.md)

### `input_shape`

Occurrences: 4

Context: ...      elif inputs_embeds is not None:             input_shape = inputs_embeds.size()[:-1]             input = i...

[View in documentation](modeling_trocr.py_docs.md)

### `inputs_embeds`

Occurrences: 15

Context: ..._mask=None,         past_key_values=None,         inputs_embeds=None,         use_cache=None,         output_atte...

[View in documentation](modeling_trocr.py_docs.md)

### `is_cross_attention`

Occurrences: 8

Context: ...lse,         bias: Optional[bool] = True,         is_cross_attention: Optional[bool] = False,         layer_idx: Optio...

[View in documentation](modeling_trocr.py_docs.md)

### `is_decoder`

Occurrences: 7

Context: ...,         dropout: Optional[float] = 0.0,         is_decoder: Optional[bool] = False,         bias: Optional[b...

[View in documentation](modeling_trocr.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ... encoder_hidden_states is not None or self.config.is_encoder_decoder                 else DynamicCache(config=self.con...

[View in documentation](modeling_trocr.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...elf.q_proj(hidden_states) * self.scaling          is_updated = False         if past_key_values is not None:  ...

[View in documentation](modeling_trocr.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...         self.layer_idx = layer_idx          self.k_proj = nn.Linear(self.kdim, embed_dim, bias=bias)     ...

[View in documentation](modeling_trocr.py_docs.md)

### `key_states`

Occurrences: 10

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_trocr.py_docs.md)

### `key_value_states`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_trocr.py_docs.md)

### `kv_cache`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).                  Contains pre-computed hidden-s...

[View in documentation](modeling_trocr.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_trocr.py_docs.md)

### `layer_idx`

Occurrences: 14

Context: ..._cross_attention: Optional[bool] = False,         layer_idx: Optional[bool] = None,     ):         super().__...

[View in documentation](modeling_trocr.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...erdrop:                     continue              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modeling_trocr.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.mod...

[View in documentation](modeling_trocr.py_docs.md)

### `layernorm_embedding`

Occurrences: 5

Context: ...elf.padding_idx,             )          if config.layernorm_embedding:             self.layernorm_embedding = nn.LayerN...

[View in documentation](modeling_trocr.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             loss = loss_fct(...

[View in documentation](modeling_trocr.py_docs.md)

### `make_positions`

Occurrences: 1

Context: ...e ignored. This is modified from fairseq's `utils.make_positions`.         """         # The series of casts and t...

[View in documentation](modeling_trocr.py_docs.md)

### `math`

Occurrences: 3

Context: ...rOCR decoder model (based on RoBERTa)."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_trocr.py_docs.md)

### `max_pos`

Occurrences: 3

Context: ... )          # expand embeddings if needed         max_pos = self.padding_idx + 1 + seq_len         if self....

[View in documentation](modeling_trocr.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...ositions = TrOCRLearnedPositionalEmbedding(config.max_position_embeddings, config.hidden_size)         else:             se...

[View in documentation](modeling_trocr.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import (     _prepare_4d_attention_mask,     _pre...

[View in documentation](modeling_trocr.py_docs.md)

### `modeling_bart`

Occurrences: 2

Context: ..._name__)   # Copied from transformers.models.bart.modeling_bart.BartLearnedPositionalEmbedding with Bart->TrOCR c...

[View in documentation](modeling_trocr.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...     _prepare_4d_causal_attention_mask, ) from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_trocr.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutputWithPastAndCrossAttentions,...

[View in documentation](modeling_trocr.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ntions, CausalLMOutputWithCrossAttentions from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_trocr.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...t_projection      def set_output_embeddings(self, new_embeddings):         self.output_projection = new_embeddings...

[View in documentation](modeling_trocr.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...urn emb.to(torch.get_default_dtype())      @torch.no_grad()     def forward(self, input_ids: torch.Tensor, ...

[View in documentation](modeling_trocr.py_docs.md)

### `num_embeddings`

Occurrences: 9

Context: ...xed maximum size.     """      def __init__(self, num_embeddings: int, embedding_dim: int):         # TrOCR is set...

[View in documentation](modeling_trocr.py_docs.md)

### `num_heads`

Occurrences: 23

Context: ...,         config,         embed_dim: int,         num_heads: int,         kdim: Optional[int] = None,        ...

[View in documentation](modeling_trocr.py_docs.md)

### `num_positions`

Occurrences: 2

Context: ...eddings of any length."""      def __init__(self, num_positions: int, embedding_dim: int, padding_idx: Optional[i...

[View in documentation](modeling_trocr.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ar(embed_dim, embed_dim, bias=bias)          self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_trocr.py_docs.md)

### `output_attentions`

Occurrences: 27

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_trocr.py_docs.md)

### `output_hidden_states`

Occurrences: 16

Context: ...che=None,         output_attentions=None,         output_hidden_states=None,         return_dict=None,         cache_pos...

[View in documentation](modeling_trocr.py_docs.md)

### `output_projection`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"output_projection.weight": "model.decoder.embed_tokens.weight"}    ...

[View in documentation](modeling_trocr.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...coder_layerdrop         self.padding_idx = config.pad_token_id         embed_scale = math.sqrt(config.hidden_siz...

[View in documentation](modeling_trocr.py_docs.md)

### `padding_idx`

Occurrences: 21

Context: ...g_dim: int):         # TrOCR is set up so that if padding_idx is specified then offset the embedding ids by 2  ...

[View in documentation](modeling_trocr.py_docs.md)

### `past_key_values`

Occurrences: 35

Context: ...ue_states: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_trocr.py_docs.md)

### `past_key_values_length`

Occurrences: 13

Context: ...f forward(         self, input_ids: torch.Tensor, past_key_values_length: int = 0, position_ids: Optional[torch.Tensor] = ...

[View in documentation](modeling_trocr.py_docs.md)

### `pixel_values`

Occurrences: 4

Context: ...url, stream=True).raw).convert("RGB")         >>> pixel_values = processor(image, return_tensors="pt").pixel_val...

[View in documentation](modeling_trocr.py_docs.md)

### `position_ids`

Occurrences: 8

Context: ...s: torch.Tensor, past_key_values_length: int = 0, position_ids: Optional[torch.Tensor] = None     ):         """...

[View in documentation](modeling_trocr.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()      def forward(         self,         input_i...

[View in documentation](modeling_trocr.py_docs.md)

### `proj_shape`

Occurrences: 4

Context: ...values.is_updated[self.layer_idx] = True          proj_shape = (bsz * self.num_heads, -1, self.head_dim)      ...

[View in documentation](modeling_trocr.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(self.vdim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_trocr.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...n_states.size()          # get query proj         query_states = self.q_proj(hidden_states) * self.scaling      ...

[View in documentation](modeling_trocr.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...sitions, embedding_dim, padding_idx)         self.register_buffer("_float_tensor", torch.FloatTensor(1))      @stat...

[View in documentation](modeling_trocr.py_docs.md)

### `requests`

Occurrences: 2

Context: ...derDecoderModel,         ... )         >>> import requests         >>> from PIL import Image          >>> # ...

[View in documentation](modeling_trocr.py_docs.md)

### `return_dict`

Occurrences: 13

Context: ...=None,         output_hidden_states=None,         return_dict=None,         cache_position=None,     ):        ...

[View in documentation](modeling_trocr.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...RGB")         >>> pixel_values = processor(image, return_tensors="pt").pixel_values         >>> text = "industry, ...

[View in documentation](modeling_trocr.py_docs.md)

### `scale_embedding`

Occurrences: 1

Context: ...d_scale = math.sqrt(config.hidden_size) if config.scale_embedding else 1.0          self.embed_tokens = TrOCRScaled...

[View in documentation](modeling_trocr.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_trocr.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...self.embed_dim = config.hidden_size          self.self_attn = TrOCRAttention(             config,            ...

[View in documentation](modeling_trocr.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...dropout = config.activation_dropout          self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)          if config...

[View in documentation](modeling_trocr.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_trocr.py_docs.md)

### `seq_len`

Occurrences: 8

Context: ...        if position_ids is None:             bsz, seq_len = input_ids.shape[:2]             position_ids = ...

[View in documentation](modeling_trocr.py_docs.md)

### `sequence_length`

Occurrences: 5

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):                 Indices of input sequence tok...

[View in documentation](modeling_trocr.py_docs.md)

### `set_decoder`

Occurrences: 1

Context: ... self.output_projection = new_embeddings      def set_decoder(self, decoder):         self.model.decoder = deco...

[View in documentation](modeling_trocr.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.model.decoder.embed_tokens      def set_input_embeddings(self, value):         self.model.decoder.embed_to...

[View in documentation](modeling_trocr.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...):         return self.output_projection      def set_output_embeddings(self, new_embeddings):         self.output_projec...

[View in documentation](modeling_trocr.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...ated_text = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]         >>> generated_text         'indu...

[View in documentation](modeling_trocr.py_docs.md)

### `src_len`

Occurrences: 11

Context: ...ates = value_states.reshape(*proj_shape)          src_len = key_states.size(1)         attn_weights = torch...

[View in documentation](modeling_trocr.py_docs.md)

### `src_seq_len`

Occurrences: 1

Context: ...        # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             encoder_attention_mask = _prepare_4d...

[View in documentation](modeling_trocr.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...: TrOCRConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _no_split_modules = ["TrOCRDecoderLaye...

[View in documentation](modeling_trocr.py_docs.md)

### `tgt_len`

Occurrences: 17

Context: ...ntion = key_value_states is not None         bsz, tgt_len, embed_dim = hidden_states.size()          # get ...

[View in documentation](modeling_trocr.py_docs.md)

### `tgt_seq_len`

Occurrences: 1

Context: ...ot None:             # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             encoder_attention_mask ...

[View in documentation](modeling_trocr.py_docs.md)

### `torch`

Occurrences: 56

Context: ...t math from typing import Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_trocr.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss  from ...activations impo...

[View in documentation](modeling_trocr.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.bart.modeling_bart.BartLearnedPositionalEm...

[View in documentation](modeling_trocr.py_docs.md)

### `transformers.models.bart.modeling_bart.BartLearnedPositionalEmbedding`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.bart.modeling_bart.BartLearnedPositionalEmbedding with Bart->TrOCR class TrOCRLearnedPositionalEmbe...

[View in documentation](modeling_trocr.py_docs.md)

### `transformers.models.bart.modeling_bart.BartScaledWordEmbedding`

Occurrences: 1

Context: ...rward(position_ids + self.offset)   # Copied from transformers.models.bart.modeling_bart.BartScaledWordEmbedding with Bart->TrOCR class TrOCRScaledWordEmbedding(n...

[View in documentation](modeling_trocr.py_docs.md)

### `type_as`

Occurrences: 1

Context: ... incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past_key_values_length) * mask         re...

[View in documentation](modeling_trocr.py_docs.md)

### `typing`

Occurrences: 1

Context: ...er model (based on RoBERTa)."""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_trocr.py_docs.md)

### `use_cache`

Occurrences: 18

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = True,         cache_position: O...

[View in documentation](modeling_trocr.py_docs.md)

### `use_learned_position_embeddings`

Occurrences: 2

Context: ...ed_scale=embed_scale         )          if config.use_learned_position_embeddings:             self.embed_positions = TrOCRLearnedP...

[View in documentation](modeling_trocr.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # retrieve input_ids and inputs_embeds  ...

[View in documentation](modeling_trocr.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(self.kdim, embed_dim, bias=bias)         self.v_proj = nn.Linear(self.vdim, embed_dim, bias=bias)     ...

[View in documentation](modeling_trocr.py_docs.md)

### `value_states`

Occurrences: 11

Context: ... generated id, we can subsequently re-use all key/value_states from cache                     curr_past_key_valu...

[View in documentation](modeling_trocr.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...ns = TrOCRScaledWordEmbedding(             config.vocab_size, config.hidden_size, self.padding_idx, embed_scal...

[View in documentation](modeling_trocr.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache = True` is incom...

[View in documentation](modeling_trocr.py_docs.md)

