# Keywords: modeling_fsmt.py

**File**: `src/transformers/models/fsmt/modeling_fsmt.py`
**Keywords extracted**: 241

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_fsmt.py_docs.md)

### `AssertionError`

Occurrences: 1

Context: ... shape2):     if shape_1 != shape2:         raise AssertionError(f"shape mismatch: {shape_1} != {shape2}")   def s...

[View in documentation](modeling_fsmt.py_docs.md)

### `Attention`

Occurrences: 8

Context: ...bed_dim = config.d_model         self.self_attn = Attention(self.embed_dim, config.encoder_attention_heads, d...

[View in documentation](modeling_fsmt.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...ary.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_fsmt.py_docs.md)

### `Bart`

Occurrences: 3

Context: ...rks as if they are separate) # # Differences with Bart: # - not using bos token # - 2 separate vocabs (s...

[View in documentation](modeling_fsmt.py_docs.md)

### `BartConfig`

Occurrences: 1

Context: ...Bart's version does # # # FSMTConfig changes with BartConfig # #    Differences with BART: #    - src/tgt voca...

[View in documentation](modeling_fsmt.py_docs.md)

### `BartModel`

Occurrences: 1

Context: ...smt  # Porting notes: # this one is modeled after BartModel* # # Currently only translation (fairseq also has...

[View in documentation](modeling_fsmt.py_docs.md)

### `BaseModelOutput`

Occurrences: 6

Context: ...rationMixin from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modeling_fsmt.py_docs.md)

### `BaseModelOutputWithPast`

Occurrences: 1

Context: ...e during generation          Returns:             BaseModelOutputWithPast or tuple:                  - the decoder's featur...

[View in documentation](modeling_fsmt.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 2

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,     Seq2SeqLMOutput,     Seq2SeqModelOutput, ) f...

[View in documentation](modeling_fsmt.py_docs.md)

### `BoolTensor`

Occurrences: 4

Context: ...e,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         encoder_outputs: Optional[tuple[...

[View in documentation](modeling_fsmt.py_docs.md)

### `ByteTensor`

Occurrences: 2

Context: ...ed_dim)*             encoder_padding_mask (`torch.ByteTensor`): binary ByteTensor of shape                 *(b...

[View in documentation](modeling_fsmt.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_fsmt.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...from torch import Tensor, nn from torch.nn import CrossEntropyLoss, LayerNorm  from ... import initialization as ini...

[View in documentation](modeling_fsmt.py_docs.md)

### `DecoderLayer`

Occurrences: 4

Context: ...ncoder_states, attentions=all_attentions)   class DecoderLayer(nn.Module):     def __init__(self, config: FSMTCo...

[View in documentation](modeling_fsmt.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_fsmt.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 3

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_fsmt.py_docs.md)

### `EncoderLayer`

Occurrences: 4

Context: ...   return padding_mask   # Helper Modules   class EncoderLayer(nn.Module):     def __init__(self, config: FSMTCo...

[View in documentation](modeling_fsmt.py_docs.md)

### `FSMTConfig`

Occurrences: 11

Context: ...ocstring, logging from .configuration_fsmt import FSMTConfig   logger = logging.get_logger(__name__)   # See a...

[View in documentation](modeling_fsmt.py_docs.md)

### `FSMTDecoder`

Occurrences: 2

Context: ...            cross_attn_weights,         )   class FSMTDecoder(nn.Module):     """     Transformer decoder consi...

[View in documentation](modeling_fsmt.py_docs.md)

### `FSMTEncoder`

Occurrences: 2

Context: ...er_norm(x)         return x, attn_weights   class FSMTEncoder(nn.Module):     """     Transformer encoder consi...

[View in documentation](modeling_fsmt.py_docs.md)

### `FSMTForConditionalGeneration`

Occurrences: 4

Context: ...d. Can be used for summarization.     """ ) class FSMTForConditionalGeneration(PretrainedFSMTModel, GenerationMixin):     base_m...

[View in documentation](modeling_fsmt.py_docs.md)

### `FSMTModel`

Occurrences: 3

Context: ...getattr(t, "shape", None)   @auto_docstring class FSMTModel(PretrainedFSMTModel):     _tied_weights_keys = { ...

[View in documentation](modeling_fsmt.py_docs.md)

### `FloatTensor`

Occurrences: 7

Context: ... padding tokens             inputs_embeds (`torch.FloatTensor`):                 embedding vectors of shape *(b...

[View in documentation](modeling_fsmt.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_fsmt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...020 The Facebook AI Research Team Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_fsmt.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...0, 1)  # B x T x C -> T x B x C             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_fsmt.py_docs.md)

### `LayerNorm`

Occurrences: 6

Context: ...Tensor, nn from torch.nn import CrossEntropyLoss, LayerNorm  from ... import initialization as init from ...a...

[View in documentation](modeling_fsmt.py_docs.md)

### `LongTensor`

Occurrences: 11

Context: ...  """         Args:             input_ids (`torch.LongTensor`): tokens in the source language of shape        ...

[View in documentation](modeling_fsmt.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...lf.padding_idx         )         self.layers = nn.ModuleList([EncoderLayer(config) for _ in range(config.encod...

[View in documentation](modeling_fsmt.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...q2SeqModelOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_fsmt.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_fsmt.py_docs.md)

### `PretrainedFSMTModel`

Occurrences: 4

Context: ...padding_mask, causal_mask   @auto_docstring class PretrainedFSMTModel(PreTrainedModel):     config: FSMTConfig     base...

[View in documentation](modeling_fsmt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ion https://huggingface.co/papers/1907.06616 # """PyTorch Fairseq model, ported from https://github.com/pyt...

[View in documentation](modeling_fsmt.py_docs.md)

### `SeqLen`

Occurrences: 1

Context: ..., Optional[Tensor]]:         """Input shape: Time(SeqLen) x Batch x Channel"""         tgt_len, bsz, embed...

[View in documentation](modeling_fsmt.py_docs.md)

### `SinusoidalPositionalEmbedding`

Occurrences: 5

Context: ...ss ``early_stopping=True`` to ``generate()``. # # SinusoidalPositionalEmbedding is slightly different from Bart's - generates # d...

[View in documentation](modeling_fsmt.py_docs.md)

### `Tensor`

Occurrences: 29

Context: ..., Optional, Union  import torch from torch import Tensor, nn from torch.nn import CrossEntropyLoss, LayerN...

[View in documentation](modeling_fsmt.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ... and inputs_embeds is not None:             raise ValueError("You cannot specify both input_ids and inputs_emb...

[View in documentation](modeling_fsmt.py_docs.md)

### `__init__`

Occurrences: 16

Context: ... Modules   class EncoderLayer(nn.Module):     def __init__(self, config: FSMTConfig):         super().__init...

[View in documentation](modeling_fsmt.py_docs.md)

### `_check_shapes`

Occurrences: 1

Context: ...  # Helper Functions, mostly for making masks def _check_shapes(shape_1, shape2):     if shape_1 != shape2:      ...

[View in documentation](modeling_fsmt.py_docs.md)

### `_get_shape`

Occurrences: 1

Context: ...finfo(t.dtype).min).type_as(t)   # Public API def _get_shape(t):     return getattr(t, "shape", None)   @auto_...

[View in documentation](modeling_fsmt.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...el_prefix = "model"      @torch.no_grad()     def _init_weights(self, module):         std = self.config.init_std...

[View in documentation](modeling_fsmt.py_docs.md)

### `_make_linear_from_emb`

Occurrences: 1

Context: ..._ids,         }         return dummy_inputs   def _make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape...

[View in documentation](modeling_fsmt.py_docs.md)

### `_prepare_fsmt_decoder_inputs`

Occurrences: 2

Context: ...ange     return x.masked_fill(mask == 0, 0)   def _prepare_fsmt_decoder_inputs(     config,     input_ids,     decoder_input_ids...

[View in documentation](modeling_fsmt.py_docs.md)

### `_reorder_buffer`

Occurrences: 1

Context: ...cross_attentions=all_cross_attns,         )   def _reorder_buffer(attn_cache, new_order):     for k, input_buffer_k...

[View in documentation](modeling_fsmt.py_docs.md)

### `activation_dropout`

Occurrences: 6

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout         self.fc1 = nn...

[View in documentation](modeling_fsmt.py_docs.md)

### `activation_fn`

Occurrences: 4

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_fsmt.py_docs.md)

### `activation_function`

Occurrences: 2

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_fsmt.py_docs.md)

### `all_attentions`

Occurrences: 6

Context: ...tput_hidden_states:* is True.                 - **all_attentions** (`Tuple(torch.FloatTensor)`): Attention weights...

[View in documentation](modeling_fsmt.py_docs.md)

### `all_cross_attns`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attns = () if output_attentions else None          for ...

[View in documentation](modeling_fsmt.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...transpose(0, 1)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_fsmt.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_fsmt.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...m, config.encoder_attention_heads, dropout=config.attention_dropout)         self.self_attn_layer_norm = LayerNorm(se...

[View in documentation](modeling_fsmt.py_docs.md)

### `attention_mask`

Occurrences: 17

Context: ...x/output/1909?run_id=6862)  """   def invert_mask(attention_mask):     """Turns 1->0, 0->1, False->True, True-> Fa...

[View in documentation](modeling_fsmt.py_docs.md)

### `attn_cache`

Occurrences: 4

Context: ...=all_cross_attns,         )   def _reorder_buffer(attn_cache, new_order):     for k, input_buffer_k in attn_ca...

[View in documentation](modeling_fsmt.py_docs.md)

### `attn_mask`

Occurrences: 4

Context: ...ey_padding_mask=decoder_padding_mask,             attn_mask=causal_mask,             output_attentions=output...

[View in documentation](modeling_fsmt.py_docs.md)

### `attn_output`

Occurrences: 7

Context: ...          assert value_states is not None         attn_output = torch.bmm(attn_probs, value_states)         ass...

[View in documentation](modeling_fsmt.py_docs.md)

### `attn_probs`

Occurrences: 2

Context: ...            attn_weights_reshaped = None          attn_probs = nn.functional.dropout(             attn_weights...

[View in documentation](modeling_fsmt.py_docs.md)

### `attn_weights`

Occurrences: 21

Context: ...dim)*         """         residual = x         x, attn_weights = self.self_attn(             query=x,           ...

[View in documentation](modeling_fsmt.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 4

Context: ...at attn_weights are included in graph             attn_weights_reshaped = attn_weights.view(bsz, self.num_heads, tgt_len,...

[View in documentation](modeling_fsmt.py_docs.md)

### `auto_docstring`

Occurrences: 6

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_fsmt import FSMTConf...

[View in documentation](modeling_fsmt.py_docs.md)

### `base_model`

Occurrences: 2

Context: ...Config):         super().__init__(config)         base_model = FSMTModel(config)         self.model = base_mod...

[View in documentation](modeling_fsmt.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...odel(PreTrainedModel):     config: FSMTConfig     base_model_prefix = "model"      @torch.no_grad()     def _init_wei...

[View in documentation](modeling_fsmt.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ... decoder_input_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):          ...

[View in documentation](modeling_fsmt.py_docs.md)

### `cache`

Occurrences: 3

Context: ...batch, tgt_len, embed_dim)*                 - the cache                 - hidden states                 -...

[View in documentation](modeling_fsmt.py_docs.md)

### `cache_key`

Occurrences: 3

Context: ...    residual = x         assert self.encoder_attn.cache_key != self.self_attn.cache_key         x, cross_attn...

[View in documentation](modeling_fsmt.py_docs.md)

### `cache_position`

Occurrences: 19

Context: ...sk=None,         output_attentions=False,         cache_position=None,     ):         residual = x          # Self...

[View in documentation](modeling_fsmt.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_fsmt.py_docs.md)

### `causal_mask`

Occurrences: 8

Context: ...ding_mask = invert_mask(decoder_padding_mask)     causal_mask = triu_onnx(fill_with_neg_inf(torch.zeros(tgt_len...

[View in documentation](modeling_fsmt.py_docs.md)

### `causal_mask_dtype`

Occurrences: 3

Context: ...nput_ids=None,     decoder_padding_mask=None,     causal_mask_dtype=torch.float32, ):     """     Prepare masks that ...

[View in documentation](modeling_fsmt.py_docs.md)

### `configuration_fsmt`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_fsmt import FSMTConfig   logger = logging.get_logger(_...

[View in documentation](modeling_fsmt.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...               curr_past_key_values = layer_state.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_fsmt.py_docs.md)

### `cross_attentions`

Occurrences: 6

Context: ...           attentions=all_self_attns,             cross_attentions=all_cross_attns,         )   def _reorder_buffer(...

[View in documentation](modeling_fsmt.py_docs.md)

### `cross_attn_weights`

Occurrences: 2

Context: ....cache_key != self.self_attn.cache_key         x, cross_attn_weights = self.encoder_attn(             query=x,        ...

[View in documentation](modeling_fsmt.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...l key/value_states from cache                     curr_past_key_values = layer_state.cross_attention_cache              ...

[View in documentation](modeling_fsmt.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...ormat (seq_len, BS, model_dim) for inputs         current_states = key if self.encoder_decoder_attention else quer...

[View in documentation](modeling_fsmt.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...coder.embed_tokens = value   @auto_docstring(     custom_intro="""     The FSMT Model with a language modeling h...

[View in documentation](modeling_fsmt.py_docs.md)

### `d_model`

Occurrences: 6

Context: ...uper().__init__()         self.embed_dim = config.d_model         self.self_attn = Attention(self.embed_dim...

[View in documentation](modeling_fsmt.py_docs.md)

### `dec_attn`

Occurrences: 1

Context: ...nsists of (dec_features, layer_state, dec_hidden, dec_attn)         decoder_outputs = self.decoder(         ...

[View in documentation](modeling_fsmt.py_docs.md)

### `dec_features`

Occurrences: 1

Context: ...        )          # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         decod...

[View in documentation](modeling_fsmt.py_docs.md)

### `dec_hidden`

Occurrences: 1

Context: ...r outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         decoder_outputs = self.decoder...

[View in documentation](modeling_fsmt.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ..._dim=self.embed_dim,             num_heads=config.decoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_fsmt.py_docs.md)

### `decoder_attention_mask`

Occurrences: 7

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         encod...

[View in documentation](modeling_fsmt.py_docs.md)

### `decoder_attentions`

Occurrences: 3

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_fsmt.py_docs.md)

### `decoder_causal_mask`

Occurrences: 3

Context: ...      decoder_padding_mask: torch.Tensor,         decoder_causal_mask: torch.Tensor,         inputs_embeds: Optional[to...

[View in documentation](modeling_fsmt.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.decoder_ffn_dim)         self.fc2 = nn.Linear(config.decoder_ffn_...

[View in documentation](modeling_fsmt.py_docs.md)

### `decoder_hidden_states`

Occurrences: 3

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modeling_fsmt.py_docs.md)

### `decoder_input_ids`

Occurrences: 28

Context: ...mt_decoder_inputs(     config,     input_ids,     decoder_input_ids=None,     decoder_padding_mask=None,     causal_m...

[View in documentation](modeling_fsmt.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 9

Context: ...or("You cannot specify both decoder_input_ids and decoder_inputs_embeds at the same time")         elif input_ids is not ...

[View in documentation](modeling_fsmt.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ... if output_attentions else None          for idx, decoder_layer in enumerate(self.layers):             # add Laye...

[View in documentation](modeling_fsmt.py_docs.md)

### `decoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.decoder_layerdrop         self.padding_idx = config.pad_token_id   ...

[View in documentation](modeling_fsmt.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ..."""     Transformer decoder consisting of *config.decoder_layers* layers. Each layer is a [`DecoderLayer`]      Ar...

[View in documentation](modeling_fsmt.py_docs.md)

### `decoder_outputs`

Occurrences: 7

Context: ...tures, layer_state, dec_hidden, dec_attn)         decoder_outputs = self.decoder(             decoder_input_ids,   ...

[View in documentation](modeling_fsmt.py_docs.md)

### `decoder_padding_mask`

Occurrences: 15

Context: ...g,     input_ids,     decoder_input_ids=None,     decoder_padding_mask=None,     causal_mask_dtype=torch.float32, ):    ...

[View in documentation](modeling_fsmt.py_docs.md)

### `dropout_probability`

Occurrences: 4

Context: ...co/papers/1909.11556 for description)             dropout_probability = torch.rand([])             if self.training and...

[View in documentation](modeling_fsmt.py_docs.md)

### `dummy_inputs`

Occurrences: 3

Context: ...eight[module.padding_idx])      @property     def dummy_inputs(self):         pad_token = self.config.pad_token_...

[View in documentation](modeling_fsmt.py_docs.md)

### `early_stopping`

Occurrences: 1

Context: ... #   to match fairseq outputs, you need to pass ``early_stopping=True`` to ``generate()``. # # SinusoidalPositiona...

[View in documentation](modeling_fsmt.py_docs.md)

### `emb_size`

Occurrences: 2

Context: ...  def _make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.Linear(voca...

[View in documentation](modeling_fsmt.py_docs.md)

### `embed_dim`

Occurrences: 45

Context: ...TConfig):         super().__init__()         self.embed_dim = config.d_model         self.self_attn = Attenti...

[View in documentation](modeling_fsmt.py_docs.md)

### `embed_pos`

Occurrences: 3

Context: ..._tokens(input_ids) * self.embed_scale             embed_pos = self.embed_positions(input_ids)         elif in...

[View in documentation](modeling_fsmt.py_docs.md)

### `embed_positions`

Occurrences: 8

Context: ...) if config.scale_embedding else 1.0         self.embed_positions = SinusoidalPositionalEmbedding(             conf...

[View in documentation](modeling_fsmt.py_docs.md)

### `embed_scale`

Occurrences: 6

Context: ...im = self.embed_tokens.embedding_dim         self.embed_scale = math.sqrt(embed_dim) if config.scale_embedding ...

[View in documentation](modeling_fsmt.py_docs.md)

### `embed_tokens`

Occurrences: 17

Context: ...lf.padding_idx = config.pad_token_id         self.embed_tokens = nn.Embedding(config.src_vocab_size, config.d_mo...

[View in documentation](modeling_fsmt.py_docs.md)

### `embedding_dim`

Occurrences: 10

Context: ...d_token_id)         embed_dim = self.embed_tokens.embedding_dim         self.embed_scale = math.sqrt(embed_dim) i...

[View in documentation](modeling_fsmt.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ...self.self_attn = Attention(self.embed_dim, config.encoder_attention_heads, dropout=config.attention_dropout)         self.s...

[View in documentation](modeling_fsmt.py_docs.md)

### `encoder_attentions`

Occurrences: 3

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )      def ge...

[View in documentation](modeling_fsmt.py_docs.md)

### `encoder_attn`

Occurrences: 3

Context: ...yer_norm = LayerNorm(self.embed_dim)         self.encoder_attn = Attention(             self.embed_dim,         ...

[View in documentation](modeling_fsmt.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...      layer_idx=layer_idx,         )         self.encoder_attn_layer_norm = LayerNorm(self.embed_dim)         self.fc1 = nn...

[View in documentation](modeling_fsmt.py_docs.md)

### `encoder_attn_mask`

Occurrences: 3

Context: ...        x,         encoder_hidden_states,         encoder_attn_mask=None,         layer_state=None,         causal_ma...

[View in documentation](modeling_fsmt.py_docs.md)

### `encoder_decoder`

Occurrences: 1

Context: ..., embed_dim, bias=bias)         self.cache_key = "encoder_decoder" if self.encoder_decoder_attention else "self"   ...

[View in documentation](modeling_fsmt.py_docs.md)

### `encoder_decoder_attention`

Occurrences: 10

Context: ...    dropout=config.attention_dropout,             encoder_decoder_attention=True,             layer_idx=layer_idx,         ) ...

[View in documentation](modeling_fsmt.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.encoder_ffn_dim)         self.fc2 = nn.Linear(config.encoder_ffn_...

[View in documentation](modeling_fsmt.py_docs.md)

### `encoder_hidden_states`

Occurrences: 12

Context: ...    def forward(         self,         x,         encoder_hidden_states,         encoder_attn_mask=None,         layer_st...

[View in documentation](modeling_fsmt.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 3

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_fsmt.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ...) if output_attentions else None         for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_fsmt.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.encoder_layerdrop         self.padding_idx = config.pad_token_id   ...

[View in documentation](modeling_fsmt.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* self attention layers. Each layer is a [`Encoder...

[View in documentation](modeling_fsmt.py_docs.md)

### `encoder_outputs`

Occurrences: 19

Context: ..._mask: Optional[torch.BoolTensor] = None,         encoder_outputs: Optional[tuple[torch.FloatTensor]] = None,      ...

[View in documentation](modeling_fsmt.py_docs.md)

### `encoder_padding_mask`

Occurrences: 9

Context: ...yerNorm(self.embed_dim)      def forward(self, x, encoder_padding_mask, output_attentions=False):         """         Ar...

[View in documentation](modeling_fsmt.py_docs.md)

### `encoder_states`

Occurrences: 6

Context: ...*(src_len, batch, embed_dim)*                 - **encoder_states** (`Tuple(torch.FloatTensor)`): all intermediate ...

[View in documentation](modeling_fsmt.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...ry#decoder-input-ids)              FSMT uses the `eos_token_id` as the starting token for `decoder_input_ids` ge...

[View in documentation](modeling_fsmt.py_docs.md)

### `fairseq`

Occurrences: 12

Context: ...iginal implementation: https://github.com/pytorch/fairseq/tree/master/examples/wmt19 # Authors: # - @alexei...

[View in documentation](modeling_fsmt.py_docs.md)

### `fill_with_neg_inf`

Occurrences: 2

Context: ...decoder_padding_mask)     causal_mask = triu_onnx(fill_with_neg_inf(torch.zeros(tgt_len, tgt_len, dtype=causal_mask_d...

[View in documentation](modeling_fsmt.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...fig.encoder_ffn_dim, self.embed_dim)         self.final_layer_norm = LayerNorm(self.embed_dim)      def forward(self...

[View in documentation](modeling_fsmt.py_docs.md)

### `final_logits_bias`

Occurrences: 1

Context: ...n layer at the end of the decoder # - doesn't use final_logits_bias # - beam search: stops as soon as num_beams == le...

[View in documentation](modeling_fsmt.py_docs.md)

### `forward`

Occurrences: 11

Context: ...l_layer_norm = LayerNorm(self.embed_dim)      def forward(self, x, encoder_padding_mask, output_attentions=...

[View in documentation](modeling_fsmt.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...         >>> model = FSMTForConditionalGeneration.from_pretrained(mname)         >>> tokenizer = AutoTokenizer.from...

[View in documentation](modeling_fsmt.py_docs.md)

### `get_decoder`

Occurrences: 1

Context: ...self):         return self.model.encoder      def get_decoder(self):         return self.model.decoder      def...

[View in documentation](modeling_fsmt.py_docs.md)

### `get_embedding`

Occurrences: 3

Context: ...PositionalEmbedding):             weight = module.get_embedding(*module.weight.shape, module.padding_idx)        ...

[View in documentation](modeling_fsmt.py_docs.md)

### `get_encoder`

Occurrences: 2

Context: ...Decoder(config)         self.post_init()      def get_encoder(self):         return self.encoder      @auto_doc...

[View in documentation](modeling_fsmt.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ns=encoder_outputs.attentions,         )      def get_input_embeddings(self):         return self.encoder.embed_tokens  ...

[View in documentation](modeling_fsmt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_fsmt import FSMTConfig   logger = logging.get_logger(__name__)   # See all FSMT models at https://hugg...

[View in documentation](modeling_fsmt.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...       self.encoder.embed_tokens = value      def get_output_embeddings(self):         return self.decoder.embed_tokens  ...

[View in documentation](modeling_fsmt.py_docs.md)

### `half_dim`

Occurrences: 3

Context: ... "Attention Is All You Need".         """         half_dim = embedding_dim // 2         emb = math.log(10000...

[View in documentation](modeling_fsmt.py_docs.md)

### `head_dim`

Occurrences: 9

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         assert self.head...

[View in documentation](modeling_fsmt.py_docs.md)

### `hidden_states`

Occurrences: 5

Context: ...      return BaseModelOutput(last_hidden_state=x, hidden_states=encoder_states, attentions=all_attentions)   clas...

[View in documentation](modeling_fsmt.py_docs.md)

### `https`

Occurrences: 6

Context: ...s under the License. # # Original implementation: https://github.com/pytorch/fairseq/tree/master/examples...

[View in documentation](modeling_fsmt.py_docs.md)

### `incremental_state`

Occurrences: 1

Context: ...def forward(         self,         input,         incremental_state: Optional[Any] = None,         timestep: Optional...

[View in documentation](modeling_fsmt.py_docs.md)

### `index_of_eos`

Occurrences: 2

Context: ...)      prev_output_tokens = input_ids.clone()     index_of_eos = (input_ids.ne(pad_token_id).sum(dim=1) - 1).uns...

[View in documentation](modeling_fsmt.py_docs.md)

### `index_select`

Occurrences: 1

Context: ... None:             attn_cache[k] = input_buffer_k.index_select(0, new_order)     return attn_cache   class Atten...

[View in documentation](modeling_fsmt.py_docs.md)

### `init_std`

Occurrences: 1

Context: ..._weights(self, module):         std = self.config.init_std         if isinstance(module, nn.Linear):        ...

[View in documentation](modeling_fsmt.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...port CrossEntropyLoss, LayerNorm  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_fsmt.py_docs.md)

### `input_buffer_k`

Occurrences: 3

Context: ...reorder_buffer(attn_cache, new_order):     for k, input_buffer_k in attn_cache.items():         if input_buffer_k ...

[View in documentation](modeling_fsmt.py_docs.md)

### `input_ids`

Occurrences: 43

Context: ...def _prepare_fsmt_decoder_inputs(     config,     input_ids,     decoder_input_ids=None,     decoder_padding_...

[View in documentation](modeling_fsmt.py_docs.md)

### `inputs_embeds`

Occurrences: 27

Context: ...tion_mask: Optional[torch.Tensor] = None,         inputs_embeds: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_fsmt.py_docs.md)

### `invert_mask`

Occurrences: 4

Context: ...mt.org/matrix/output/1909?run_id=6862)  """   def invert_mask(attention_mask):     """Turns 1->0, 0->1, False->...

[View in documentation](modeling_fsmt.py_docs.md)

### `is_updated`

Occurrences: 4

Context: ...ayer_state, EncoderDecoderCache):                 is_updated = layer_state.is_updated.get(self.layer_idx)     ...

[View in documentation](modeling_fsmt.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...ttention = encoder_decoder_attention         self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_fsmt.py_docs.md)

### `key_padding_mask`

Occurrences: 11

Context: ...          query=x,             key=x,             key_padding_mask=encoder_padding_mask,             output_attentio...

[View in documentation](modeling_fsmt.py_docs.md)

### `key_states`

Occurrences: 11

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_fsmt.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ... if v is not None)         return BaseModelOutput(last_hidden_state=x, hidden_states=encoder_states, attentions=all_a...

[View in documentation](modeling_fsmt.py_docs.md)

### `layer_cross_attn`

Occurrences: 2

Context: ...        continue              x, layer_self_attn, layer_cross_attn = decoder_layer(                 x,              ...

[View in documentation](modeling_fsmt.py_docs.md)

### `layer_idx`

Occurrences: 14

Context: ...dule):     def __init__(self, config: FSMTConfig, layer_idx=None):         super().__init__()         self.em...

[View in documentation](modeling_fsmt.py_docs.md)

### `layer_self_attn`

Occurrences: 2

Context: ...rop:                     continue              x, layer_self_attn, layer_cross_attn = decoder_layer(               ...

[View in documentation](modeling_fsmt.py_docs.md)

### `layer_state`

Occurrences: 17

Context: ...n_states,         encoder_attn_mask=None,         layer_state=None,         causal_mask=None,         decoder_p...

[View in documentation](modeling_fsmt.py_docs.md)

### `lin_layer`

Occurrences: 3

Context: ...:     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.Linear(vocab_size, emb_size, bias=False)    ...

[View in documentation](modeling_fsmt.py_docs.md)

### `lm_logits`

Occurrences: 4

Context: ... cache_position=cache_position,         )         lm_logits = outputs[0]          masked_lm_loss = None      ...

[View in documentation](modeling_fsmt.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             # TODO(SS): do w...

[View in documentation](modeling_fsmt.py_docs.md)

### `make_padding_mask`

Occurrences: 2

Context: ...ding_mask is None:         decoder_padding_mask = make_padding_mask(decoder_input_ids, pad_token_id)     else:       ...

[View in documentation](modeling_fsmt.py_docs.md)

### `make_positions`

Occurrences: 2

Context: ...= 0         return emb      @staticmethod     def make_positions(tensor, padding_idx: int):         """         Re...

[View in documentation](modeling_fsmt.py_docs.md)

### `make_weight`

Occurrences: 2

Context: ...m_positions, embedding_dim, padding_idx)      def make_weight(self, num_positions, embedding_dim, padding_idx):...

[View in documentation](modeling_fsmt.py_docs.md)

### `masked_fill`

Occurrences: 4

Context: ...+ diagonal     mask = mask >= arange     return x.masked_fill(mask == 0, 0)   def _prepare_fsmt_decoder_inputs(...

[View in documentation](modeling_fsmt.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ... values in labels by `pad_token_id`     input_ids.masked_fill_(input_ids == -100, pad_token_id)      prev_output...

[View in documentation](modeling_fsmt.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...        )         lm_logits = outputs[0]          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_fsmt.py_docs.md)

### `math`

Occurrences: 4

Context: ...rch/fairseq/tree/master/examples/wmt19"""  import math from typing import Any, Optional, Union  import t...

[View in documentation](modeling_fsmt.py_docs.md)

### `max_pos`

Occurrences: 3

Context: ...""         bsz, seq_len = input.shape[:2]         max_pos = self.padding_idx + 1 + seq_len         if max_p...

[View in documentation](modeling_fsmt.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...SinusoidalPositionalEmbedding(             config.max_position_embeddings + self.padding_idx + 1, embed_dim, self.padding_i...

[View in documentation](modeling_fsmt.py_docs.md)

### `model_dim`

Occurrences: 5

Context: ...   # Convert to FSMT output format: (BS, seq_len, model_dim) -> (seq_len, BS, model_dim)         x = x.transp...

[View in documentation](modeling_fsmt.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_fsmt.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...eq2SeqLMOutput,     Seq2SeqModelOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_fsmt.py_docs.md)

### `n_layers`

Occurrences: 1

Context: ...           During training might not be of length n_layers because of layer dropout.         """         # c...

[View in documentation](modeling_fsmt.py_docs.md)

### `new_order`

Occurrences: 2

Context: ...ttns,         )   def _reorder_buffer(attn_cache, new_order):     for k, input_buffer_k in attn_cache.items()...

[View in documentation](modeling_fsmt.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...onfig     base_model_prefix = "model"      @torch.no_grad()     def _init_weights(self, module):         st...

[View in documentation](modeling_fsmt.py_docs.md)

### `num_beams`

Occurrences: 6

Context: ...nal_logits_bias # - beam search: stops as soon as num_beams == len(hypos) (whereas transformers #   is not sa...

[View in documentation](modeling_fsmt.py_docs.md)

### `num_embeddings`

Occurrences: 4

Context: ... = False      @staticmethod     def get_embedding(num_embeddings, embedding_dim, padding_idx):         """        ...

[View in documentation](modeling_fsmt.py_docs.md)

### `num_heads`

Occurrences: 20

Context: ...            embed_dim=self.embed_dim,             num_heads=config.decoder_attention_heads,             dropo...

[View in documentation](modeling_fsmt.py_docs.md)

### `num_positions`

Occurrences: 4

Context: ...itions is needed.     """      def __init__(self, num_positions, embedding_dim, padding_idx):         super().__i...

[View in documentation](modeling_fsmt.py_docs.md)

### `num_return_sequences`

Occurrences: 1

Context: ... outputs = model.generate(input_ids, num_beams=5, num_return_sequences=3)         >>> tokenizer.decode(outputs[0], skip_...

[View in documentation](modeling_fsmt.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_fsmt.py_docs.md)

### `output_attentions`

Occurrences: 33

Context: ...)      def forward(self, x, encoder_padding_mask, output_attentions=False):         """         Args:             x (...

[View in documentation](modeling_fsmt.py_docs.md)

### `output_hidden_states`

Occurrences: 21

Context: ...         output_attentions: bool = False,         output_hidden_states: bool = False,         return_dict: bool = True, ...

[View in documentation](modeling_fsmt.py_docs.md)

### `output_projection`

Occurrences: 3

Context: ...ayers)])  # type: list[DecoderLayer]         self.output_projection = nn.Linear(config.d_model, config.tgt_vocab_size...

[View in documentation](modeling_fsmt.py_docs.md)

### `pad_token`

Occurrences: 3

Context: ...    @property     def dummy_inputs(self):         pad_token = self.config.pad_token_id         input_ids = to...

[View in documentation](modeling_fsmt.py_docs.md)

### `pad_token_id`

Occurrences: 13

Context: ...s is not called during     generation     """     pad_token_id = config.pad_token_id     if decoder_input_ids is...

[View in documentation](modeling_fsmt.py_docs.md)

### `padding_idx`

Occurrences: 28

Context: ...module.get_embedding(*module.weight.shape, module.padding_idx)             init.copy_(module.weight, weight)   ...

[View in documentation](modeling_fsmt.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...padding_idx=1):     """True for pad tokens"""     padding_mask = input_ids.eq(padding_idx)     if not padding_ma...

[View in documentation](modeling_fsmt.py_docs.md)

### `past_key_values`

Occurrences: 22

Context: ...ts_embeds: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         use_cache: Optio...

[View in documentation](modeling_fsmt.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...spond to padding tokens             # and create `position_ids` where inputs_embeds[:, :, 0] == 0             po...

[View in documentation](modeling_fsmt.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...  self.decoder = FSMTDecoder(config)         self.post_init()      def get_encoder(self):         return self...

[View in documentation](modeling_fsmt.py_docs.md)

### `prepare_decoder_input_ids_from_labels`

Occurrences: 1

Context: ...ns=outputs.encoder_attentions,         )      def prepare_decoder_input_ids_from_labels(self, labels: torch.Tensor):         return shift...

[View in documentation](modeling_fsmt.py_docs.md)

### `prev_output_tokens`

Occurrences: 4

Context: ...asked_fill_(input_ids == -100, pad_token_id)      prev_output_tokens = input_ids.clone()     index_of_eos = (input_ids...

[View in documentation](modeling_fsmt.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_fsmt.py_docs.md)

### `query_states`

Occurrences: 4

Context: ..._state.is_updated[self.layer_idx] = True          query_states = self.q_proj(query) * self.scaling          # Re...

[View in documentation](modeling_fsmt.py_docs.md)

### `reference_path`

Occurrences: 4

Context: ..._DIR/val.source $SAVE_DIR/test_translations.txt --reference_path $DATA_DIR/val.target --score_path $SAVE_DIR/test_...

[View in documentation](modeling_fsmt.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...        self.weight.detach_()         self.weight.requires_grad = False      @staticmethod     def get_embedding(...

[View in documentation](modeling_fsmt.py_docs.md)

### `return_dict`

Occurrences: 22

Context: ...      output_hidden_states: bool = False,         return_dict: bool = True,     ):         """         Args:   ...

[View in documentation](modeling_fsmt.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... ли?"         >>> input_ids = tokenizer(src_text, return_tensors="pt").input_ids         >>> outputs = model.gener...

[View in documentation](modeling_fsmt.py_docs.md)

### `run_eval`

Occurrences: 4

Context: ...TH="src:examples/seq2seq" python examples/seq2seq/run_eval.py facebook/wmt19-$PAIR $DATA_DIR/val.source $SAV...

[View in documentation](modeling_fsmt.py_docs.md)

### `run_id`

Occurrences: 3

Context: ... 41.3 http://matrix.statmt.org/matrix/output/1907?run_id=6937)   # de-en  export PAIR=de-en export DATA_DI...

[View in documentation](modeling_fsmt.py_docs.md)

### `scale_embedding`

Occurrences: 3

Context: ...aren't shared #    - needs a language pair #    - scale_embedding are True # #    some unused args were removed too...

[View in documentation](modeling_fsmt.py_docs.md)

### `score_id`

Occurrences: 1

Context: ... 36.4 http://matrix.statmt.org/matrix/output/1914?score_id=37605)   # ru-en  export PAIR=ru-en export DATA_D...

[View in documentation](modeling_fsmt.py_docs.md)

### `score_path`

Occurrences: 4

Context: ...tions.txt --reference_path $DATA_DIR/val.target --score_path $SAVE_DIR/test_bleu.json --bs $BS --task translat...

[View in documentation](modeling_fsmt.py_docs.md)

### `self_attention`

Occurrences: 1

Context: ...    encoder_decoder_attention=False,  # otherwise self_attention         layer_idx=None,     ):         super().__...

[View in documentation](modeling_fsmt.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...               curr_past_key_values = layer_state.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_fsmt.py_docs.md)

### `self_attn`

Occurrences: 5

Context: ...     self.embed_dim = config.d_model         self.self_attn = Attention(self.embed_dim, config.encoder_attent...

[View in documentation](modeling_fsmt.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...s, dropout=config.attention_dropout)         self.self_attn_layer_norm = LayerNorm(self.embed_dim)         self.dropout ...

[View in documentation](modeling_fsmt.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...residual = x          # Self Attention         x, self_attn_weights = self.self_attn(             query=x,           ...

[View in documentation](modeling_fsmt.py_docs.md)

### `seq_len`

Occurrences: 9

Context: ...x (`torch.Tensor`): input to the layer of shape *(seq_len, batch, embed_dim)*             encoder_padding_m...

[View in documentation](modeling_fsmt.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modeling_fsmt.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...        return self.encoder.embed_tokens      def set_input_embeddings(self, value):         self.encoder.embed_tokens =...

[View in documentation](modeling_fsmt.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...        return self.decoder.embed_tokens      def set_output_embeddings(self, value):         self.decoder.embed_tokens =...

[View in documentation](modeling_fsmt.py_docs.md)

### `shift_tokens_right`

Occurrences: 3

Context: ...er_input_ids is None:         decoder_input_ids = shift_tokens_right(input_ids, pad_token_id)     bsz, tgt_len = decod...

[View in documentation](modeling_fsmt.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...ences=3)         >>> tokenizer.decode(outputs[0], skip_special_tokens=True)         "Machine learning is great, isn't i...

[View in documentation](modeling_fsmt.py_docs.md)

### `src_len`

Occurrences: 14

Context: ...nary ByteTensor of shape                 *(batch, src_len)* where padding elements are indicated by `1`.   ...

[View in documentation](modeling_fsmt.py_docs.md)

### `src_text`

Occurrences: 2

Context: ...AutoTokenizer.from_pretrained(mname)          >>> src_text = "Машинное обучение - это здорово, не так ли?"  ...

[View in documentation](modeling_fsmt.py_docs.md)

### `src_vocab_size`

Occurrences: 1

Context: ...d         self.embed_tokens = nn.Embedding(config.src_vocab_size, config.d_model, config.pad_token_id)         emb...

[View in documentation](modeling_fsmt.py_docs.md)

### `t_src`

Occurrences: 1

Context: ...ents are indicated by `1`.             for t_tgt, t_src is excluded (or masked out), =0 means it is      ...

[View in documentation](modeling_fsmt.py_docs.md)

### `t_tgt`

Occurrences: 1

Context: ...ng elements are indicated by `1`.             for t_tgt, t_src is excluded (or masked out), =0 means it i...

[View in documentation](modeling_fsmt.py_docs.md)

### `target_sequence_length`

Occurrences: 4

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):             Indices of decoder in...

[View in documentation](modeling_fsmt.py_docs.md)

### `test_bleu`

Occurrences: 4

Context: ..._path $DATA_DIR/val.target --score_path $SAVE_DIR/test_bleu.json --bs $BS --task translation --num_beams $NUM...

[View in documentation](modeling_fsmt.py_docs.md)

### `test_translations`

Occurrences: 4

Context: ...cebook/wmt19-$PAIR $DATA_DIR/val.source $SAVE_DIR/test_translations.txt --reference_path $DATA_DIR/val.target --score...

[View in documentation](modeling_fsmt.py_docs.md)

### `tgt_len`

Occurrences: 16

Context: ...ft_tokens_right(input_ids, pad_token_id)     bsz, tgt_len = decoder_input_ids.size()     if decoder_padding...

[View in documentation](modeling_fsmt.py_docs.md)

### `tgt_vocab_size`

Occurrences: 3

Context: ...0         self.embed_tokens = nn.Embedding(config.tgt_vocab_size, config.d_model, self.padding_idx)         embed_...

[View in documentation](modeling_fsmt.py_docs.md)

### `torch`

Occurrences: 70

Context: ...h from typing import Any, Optional, Union  import torch from torch import Tensor, nn from torch.nn import...

[View in documentation](modeling_fsmt.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...n  import torch from torch import Tensor, nn from torch.nn import CrossEntropyLoss, LayerNorm  from ... impo...

[View in documentation](modeling_fsmt.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...stops as soon as num_beams == len(hypos) (whereas transformers #   is not satisfied there and will continue sear...

[View in documentation](modeling_fsmt.py_docs.md)

### `triu_onnx`

Occurrences: 2

Context: ....dim() == 2     return attention_mask.eq(0)   def triu_onnx(x, diagonal=0):     l = x.shape[0]     arange = t...

[View in documentation](modeling_fsmt.py_docs.md)

### `type_as`

Occurrences: 2

Context: ... return t.float().fill_(torch.finfo(t.dtype).min).type_as(t)   # Public API def _get_shape(t):     return g...

[View in documentation](modeling_fsmt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...q/tree/master/examples/wmt19"""  import math from typing import Any, Optional, Union  import torch from to...

[View in documentation](modeling_fsmt.py_docs.md)

### `use_cache`

Occurrences: 17

Context: ...ork here. # # Other changes: #  - doesn't support use_cache as Bart's version does # # # FSMTConfig changes w...

[View in documentation](modeling_fsmt.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # make masks if user doesn't supply     ...

[View in documentation](modeling_fsmt.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_fsmt.py_docs.md)

### `value_states`

Occurrences: 12

Context: ... generated id, we can subsequently re-use all key/value_states from cache                     curr_past_key_valu...

[View in documentation](modeling_fsmt.py_docs.md)

### `vocab_size`

Occurrences: 4

Context: ...ummy_inputs   def _make_linear_from_emb(emb):     vocab_size, emb_size = emb.weight.shape     lin_layer = nn.L...

[View in documentation](modeling_fsmt.py_docs.md)

