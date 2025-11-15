# Keywords: modeling_pop2piano.py

**File**: `src/transformers/models/pop2piano/modeling_pop2piano.py`
**Keywords extracted**: 280

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_pop2piano.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 3

Context: ...tionMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_pop2piano.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...left. Indices can be obtained using             [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and [`PreTr...

[View in documentation](modeling_pop2piano.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPastAndCrossAttentions, Seq2S...

[View in documentation](modeling_pop2piano.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 2

Context: ... from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPastAndCrossAttentions, Seq2SeqLMOutput from ...modeling_utils import Pr...

[View in documentation](modeling_pop2piano.py_docs.md)

### `BlockMask`

Occurrences: 2

Context: ...    from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_attention import m...

[View in documentation](modeling_pop2piano.py_docs.md)

### `BoolTensor`

Occurrences: 2

Context: ...e,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         encoder_outputs: Optional[tuple[...

[View in documentation](modeling_pop2piano.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_pop2piano.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from transformers.generation import GenerationCo...

[View in documentation](modeling_pop2piano.py_docs.md)

### `DenseReluDense`

Occurrences: 3

Context: ...         if config.is_gated_act:             self.DenseReluDense = Pop2PianoDenseGatedActDense(config)         els...

[View in documentation](modeling_pop2piano.py_docs.md)

### `DynamicCache`

Occurrences: 5

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_pop2piano.py_docs.md)

### `EncDecAttention`

Occurrences: 2

Context: ... = None):         super().__init__()         self.EncDecAttention = Pop2PianoAttention(config, has_relative_attenti...

[View in documentation](modeling_pop2piano.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 5

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_pop2piano.py_docs.md)

### `FloatTensor`

Occurrences: 10

Context: ...puts(         self,         input_features: torch.FloatTensor,         composer: str,         generation_config...

[View in documentation](modeling_pop2piano.py_docs.md)

### `FusedRMSNorm`

Occurrences: 3

Context: ...m = True  try:     from apex.normalization import FusedRMSNorm      _load_pop2piano_layer_norm = False      logg...

[View in documentation](modeling_pop2piano.py_docs.md)

### `GenerateBeamEncoderDecoderOutput`

Occurrences: 1

Context: ...oderOutput`],                     - [`~generation.GenerateBeamEncoderDecoderOutput`]         """          if generation_config is No...

[View in documentation](modeling_pop2piano.py_docs.md)

### `GenerateEncoderDecoderOutput`

Occurrences: 1

Context: ...`] types are:                     - [`~generation.GenerateEncoderDecoderOutput`],                     - [`~generation.GenerateBe...

[View in documentation](modeling_pop2piano.py_docs.md)

### `GenerationConfig`

Occurrences: 5

Context: ...sEntropyLoss  from transformers.generation import GenerationConfig  from ... import initialization as init from ...a...

[View in documentation](modeling_pop2piano.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import Attention...

[View in documentation](modeling_pop2piano.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ntionMaskConverter from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...-8 # Copyright 2023 The Pop2Piano Authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_pop2piano.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...ill use it instead of Pop2PianoLayerNorm") except ImportError:     # using the normal Pop2PianoLayerNorm     pa...

[View in documentation](modeling_pop2piano.py_docs.md)

### `LongTensor`

Occurrences: 8

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.F...

[View in documentation](modeling_pop2piano.py_docs.md)

### `Mesh`

Occurrences: 1

Context: ...x_distance=128):         """         Adapted from Mesh Tensorflow:         https://github.com/tensorflow...

[View in documentation](modeling_pop2piano.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ... *decoder_*.         Return:             [`~utils.ModelOutput`] or `torch.LongTensor`: A [`~utils.ModelOutput`]...

[View in documentation](modeling_pop2piano.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...coder = config.is_decoder         self.layer = nn.ModuleList()         self.layer.append(             Pop2Pian...

[View in documentation](modeling_pop2piano.py_docs.md)

### `Optional`

Occurrences: 21

Context: ...l."""  import copy import math from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_pop2piano.py_docs.md)

### `Pop2PianoAttention`

Occurrences: 4

Context: ...5Attention with T5->Pop2Piano,t5->pop2piano class Pop2PianoAttention(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `Pop2PianoBlock`

Occurrences: 3

Context: ...t5.T5Block with T5->Pop2Piano,t5->pop2piano class Pop2PianoBlock(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_pop2piano.py_docs.md)

### `Pop2PianoConcatEmbeddingToMel`

Occurrences: 4

Context: ...ht, factor * 1.0)         elif isinstance(module, Pop2PianoConcatEmbeddingToMel):             init.normal_(module.embedding.weigh...

[View in documentation](modeling_pop2piano.py_docs.md)

### `Pop2PianoConfig`

Occurrences: 7

Context: ...ing, logging from .configuration_pop2piano import Pop2PianoConfig   if is_torch_flex_attn_available():     from tor...

[View in documentation](modeling_pop2piano.py_docs.md)

### `Pop2PianoDenseActDense`

Occurrences: 3

Context: ...seActDense with T5->Pop2Piano,t5->pop2piano class Pop2PianoDenseActDense(nn.Module):     def __init__(self, config: Pop2Pi...

[View in documentation](modeling_pop2piano.py_docs.md)

### `Pop2PianoDenseGatedActDense`

Occurrences: 3

Context: ..._t5.T5DenseGatedActDense with T5->Pop2Piano class Pop2PianoDenseGatedActDense(nn.Module):     def __init__(self, config: Pop2Pi...

[View in documentation](modeling_pop2piano.py_docs.md)

### `Pop2PianoForConditionalGeneration`

Occurrences: 3

Context: ...std=factor * 1.0)         elif isinstance(module, Pop2PianoForConditionalGeneration):             init.normal_(module.shared.weight, ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `Pop2PianoLayerCrossAttention`

Occurrences: 2

Context: ...sAttention with T5->Pop2Piano,t5->pop2piano class Pop2PianoLayerCrossAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_pop2piano.py_docs.md)

### `Pop2PianoLayerFF`

Occurrences: 2

Context: ...t5.modeling_t5.T5LayerFF with T5->Pop2Piano class Pop2PianoLayerFF(nn.Module):     def __init__(self, config: Pop2Pi...

[View in documentation](modeling_pop2piano.py_docs.md)

### `Pop2PianoLayerNorm`

Occurrences: 10

Context: ...rmalization.FusedRMSNorm - will use it instead of Pop2PianoLayerNorm") except ImportError:     # using the normal Pop2...

[View in documentation](modeling_pop2piano.py_docs.md)

### `Pop2PianoLayerSelfAttention`

Occurrences: 2

Context: ...fAttention with T5->Pop2Piano,t5->pop2piano class Pop2PianoLayerSelfAttention(nn.Module):     def __init__(self, config, has_re...

[View in documentation](modeling_pop2piano.py_docs.md)

### `Pop2PianoPreTrainedModel`

Occurrences: 4

Context: ...(cross-attention weights)   @auto_docstring class Pop2PianoPreTrainedModel(PreTrainedModel):     config: Pop2PianoConfig    ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `Pop2PianoStack`

Occurrences: 3

Context: ...ken_id)          return shifted_input_ids   class Pop2PianoStack(Pop2PianoPreTrainedModel):     # Copied from tran...

[View in documentation](modeling_pop2piano.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ns, Seq2SeqLMOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, is_torch_fle...

[View in documentation](modeling_pop2piano.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...tained using             [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and [`PreTrainedTokenizer.__call__`] for...

[View in documentation](modeling_pop2piano.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Pop2Piano model."""  import copy import math from...

[View in documentation](modeling_pop2piano.py_docs.md)

### `SelfAttention`

Occurrences: 2

Context: ... = None):         super().__init__()         self.SelfAttention = Pop2PianoAttention(             config, has_rel...

[View in documentation](modeling_pop2piano.py_docs.md)

### `ValueError`

Occurrences: 10

Context: ...decoder_start_token_id is None:             raise ValueError(                 "self.model.config.decoder_start...

[View in documentation](modeling_pop2piano.py_docs.md)

### `__init__`

Occurrences: 23

Context: ...iano class Pop2PianoLayerNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...32_modules = ["wo"]      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_pop2piano.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 3

Context: ...causal mask here (4D).         causal_mask = self._prepare_4d_causal_attention_mask_with_cache_position(             attention_mask,             sequence...

[View in documentation](modeling_pop2piano.py_docs.md)

### `_relative_position_bucket`

Occurrences: 2

Context: ..._checkpointing = False      @staticmethod     def _relative_position_bucket(relative_position, bidirectional=True, num_bucket...

[View in documentation](modeling_pop2piano.py_docs.md)

### `_shift_right`

Occurrences: 3

Context: ...n=0.0, std=factor * ((d_model) ** -0.5))      def _shift_right(self, input_ids):         decoder_start_token_id ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `_update_causal_mask`

Occurrences: 3

Context: ...config.is_decoder:             causal_mask = self._update_causal_mask(                 attention_mask,                 ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None         all_c...

[View in documentation](modeling_pop2piano.py_docs.md)

### `all_cross_attentions`

Occurrences: 5

Context: ...tions = () if output_attentions else None         all_cross_attentions = () if (output_attentions and self.is_decoder) e...

[View in documentation](modeling_pop2piano.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...  encoder_extended_attention_mask = None          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_pop2piano.py_docs.md)

### `apex.normalization`

Occurrences: 2

Context: ... _load_pop2piano_layer_norm = True  try:     from apex.normalization import FusedRMSNorm      _load_pop2piano_layer_no...

[View in documentation](modeling_pop2piano.py_docs.md)

### `attention_mask`

Occurrences: 59

Context: ...ard(         self,         hidden_states,         attention_mask=None,         position_bias=None,         past_ke...

[View in documentation](modeling_pop2piano.py_docs.md)

### `attention_output`

Occurrences: 6

Context: ...n_states = self.layer_norm(hidden_states)         attention_output = self.SelfAttention(             normed_hidden_s...

[View in documentation](modeling_pop2piano.py_docs.md)

### `attention_outputs`

Occurrences: 4

Context: ...hidden_states = self_attention_outputs[0]         attention_outputs = self_attention_outputs[1:]  # Keep self-attenti...

[View in documentation](modeling_pop2piano.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ... rely on its `is_causal` argument instead of its `attn_mask` argument, in         # order to dispatch on Flas...

[View in documentation](modeling_pop2piano.py_docs.md)

### `attn_output`

Occurrences: 8

Context: ... p=self.dropout, training=self.training)          attn_output = torch.matmul(attn_weights, value_states)       ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `attn_weights`

Occurrences: 5

Context: ...ch_size, n_heads, seq_length, key_length)         attn_weights = nn.functional.softmax(scores.float(), dim=-1).t...

[View in documentation](modeling_pop2piano.py_docs.md)

### `auto_docstring`

Occurrences: 4

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, is_torch_flex_attn_available, is_torchdynamo_com...

[View in documentation](modeling_pop2piano.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...PreTrainedModel):     config: Pop2PianoConfig     base_model_prefix = "transformer"     output_modalities = "audio"  ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `batch_size`

Occurrences: 26

Context: ...ey_value_states).         """         # Input is (batch_size, seq_length, dim)         # Mask is (batch_size, ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `cache`

Occurrences: 10

Context: ...can subsequently re-use all key/value_states from cache                 curr_past_key_values = past_key_v...

[View in documentation](modeling_pop2piano.py_docs.md)

### `cache_position`

Occurrences: 38

Context: ...bias(self, query_length, key_length, device=None, cache_position=None):         """Compute binned relative positio...

[View in documentation](modeling_pop2piano.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_pop2piano.py_docs.md)

### `causal_mask`

Occurrences: 28

Context: ...             if mask is not None:                 causal_mask = mask[:, :, :, : key_states.shape[-2]]          ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `clamp_value`

Occurrences: 9

Context: ...hidden_states.dtype == torch.float16:             clamp_value = torch.where(                 torch.isinf(hidden...

[View in documentation](modeling_pop2piano.py_docs.md)

### `composer_embedding`

Occurrences: 2

Context: ..._shifted = index_value - embedding_offset         composer_embedding = self.embedding(index_shifted).unsqueeze(1)     ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `composer_to_feature_token`

Occurrences: 13

Context: ...r tokens that are **padded**.         """         composer_to_feature_token = generation_config.composer_to_feature_token    ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `composer_token`

Occurrences: 1

Context: ...ncatenate mel-conditioner tokens(which depends on composer_token)         # at the front of input_features.       ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `composer_value`

Occurrences: 6

Context: ...oser received - {composer}"             )         composer_value = composer_to_feature_token[composer]         com...

[View in documentation](modeling_pop2piano.py_docs.md)

### `composer_vocab_size`

Occurrences: 4

Context: ...lf.embedding = nn.Embedding(num_embeddings=config.composer_vocab_size, embedding_dim=config.d_model)      def forward(s...

[View in documentation](modeling_pop2piano.py_docs.md)

### `compute_bias`

Occurrences: 2

Context: ...f_large)         return relative_buckets      def compute_bias(self, query_length, key_length, device=None, cach...

[View in documentation](modeling_pop2piano.py_docs.md)

### `context_position`

Occurrences: 3

Context: ...ce         if cache_position is None:             context_position = torch.arange(query_length, dtype=torch.long, de...

[View in documentation](modeling_pop2piano.py_docs.md)

### `copy`

Occurrences: 5

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](modeling_pop2piano.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_pop2piano.py_docs.md)

### `cross_attention_outputs`

Occurrences: 3

Context: ...t None         if do_cross_attention:             cross_attention_outputs = self.layer[1](                 hidden_states,  ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `cross_attentions`

Occurrences: 4

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_states = curr_past_key_values.lay...

[View in documentation](modeling_pop2piano.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...e all key/value_states from cache                 curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_pop2piano.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...      return inputs_embeds   @auto_docstring(     custom_intro="""     Pop2Piano Model with a `language modeling...

[View in documentation](modeling_pop2piano.py_docs.md)

### `d_ff`

Occurrences: 7

Context: ...       self.wi = nn.Linear(config.d_model, config.d_ff, bias=False)         self.wo = nn.Linear(config.d...

[View in documentation](modeling_pop2piano.py_docs.md)

### `d_kv`

Occurrences: 2

Context: ....d_model         self.key_value_proj_dim = config.d_kv         self.n_heads = config.num_heads         s...

[View in documentation](modeling_pop2piano.py_docs.md)

### `d_model`

Occurrences: 29

Context: ...r().__init__()         self.wi = nn.Linear(config.d_model, config.d_ff, bias=False)         self.wo = nn.Li...

[View in documentation](modeling_pop2piano.py_docs.md)

### `decoder_attention_mask`

Occurrences: 3

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         encod...

[View in documentation](modeling_pop2piano.py_docs.md)

### `decoder_attentions`

Occurrences: 1

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_pop2piano.py_docs.md)

### `decoder_config`

Occurrences: 4

Context: ...encoder = Pop2PianoStack(encoder_config)          decoder_config = copy.deepcopy(config)         decoder_config.is...

[View in documentation](modeling_pop2piano.py_docs.md)

### `decoder_hidden_states`

Occurrences: 1

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modeling_pop2piano.py_docs.md)

### `decoder_input_ids`

Occurrences: 8

Context: ...mask: Optional[torch.FloatTensor] = None,         decoder_input_ids: Optional[torch.LongTensor] = None,         decod...

[View in documentation](modeling_pop2piano.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 3

Context: ...ures: Optional[torch.FloatTensor] = None,         decoder_inputs_embeds: Optional[torch.FloatTensor] = None,         labe...

[View in documentation](modeling_pop2piano.py_docs.md)

### `decoder_outputs`

Occurrences: 7

Context: ...lf._shift_right(labels)          # Decode         decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modeling_pop2piano.py_docs.md)

### `decoder_start_token_id`

Occurrences: 5

Context: ...)      def _shift_right(self, input_ids):         decoder_start_token_id = self.config.decoder_start_token_id         pad_...

[View in documentation](modeling_pop2piano.py_docs.md)

### `dense_act_fn`

Occurrences: 2

Context: ...ig.dropout_rate)         self.act = ACT2FN[config.dense_act_fn]      def forward(self, hidden_states):         h...

[View in documentation](modeling_pop2piano.py_docs.md)

### `do_cross_attention`

Occurrences: 2

Context: ...ates, min=-clamp_value, max=clamp_value)          do_cross_attention = self.is_decoder and encoder_hidden_states is no...

[View in documentation](modeling_pop2piano.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ... generate(), e.g. `.generate(inputs, num_beams=4, do_sample=True)`. For an overview of generation         str...

[View in documentation](modeling_pop2piano.py_docs.md)

### `dropout_rate`

Occurrences: 7

Context: ...s=False)         self.dropout = nn.Dropout(config.dropout_rate)         self.act = ACT2FN[config.dense_act_fn]  ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `embed_tokens`

Occurrences: 6

Context: ...):         super().__init__(config)          self.embed_tokens = nn.Embedding(config.vocab_size, config.d_model)...

[View in documentation](modeling_pop2piano.py_docs.md)

### `embedding_dim`

Occurrences: 1

Context: ...edding(num_embeddings=config.composer_vocab_size, embedding_dim=config.d_model)      def forward(self, feature, i...

[View in documentation](modeling_pop2piano.py_docs.md)

### `embedding_offset`

Occurrences: 5

Context: ...del)      def forward(self, feature, index_value, embedding_offset):         index_shifted = index_value - embedding...

[View in documentation](modeling_pop2piano.py_docs.md)

### `encoder_attention_mask`

Occurrences: 7

Context: ...None,         encoder_hidden_states=None,         encoder_attention_mask=None,         encoder_decoder_position_bias=None,...

[View in documentation](modeling_pop2piano.py_docs.md)

### `encoder_attentions`

Occurrences: 1

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )      @torch...

[View in documentation](modeling_pop2piano.py_docs.md)

### `encoder_batch_size`

Occurrences: 2

Context: ...nd encoder_hidden_states is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_stat...

[View in documentation](modeling_pop2piano.py_docs.md)

### `encoder_config`

Occurrences: 4

Context: ... = Pop2PianoConcatEmbeddingToMel(config)          encoder_config = copy.deepcopy(config)         encoder_config.is...

[View in documentation](modeling_pop2piano.py_docs.md)

### `encoder_decoder_position_bias`

Occurrences: 5

Context: ...one,         encoder_attention_mask=None,         encoder_decoder_position_bias=None,         past_key_values=None,         use_c...

[View in documentation](modeling_pop2piano.py_docs.md)

### `encoder_extended_attention_mask`

Occurrences: 3

Context: ...n_shape, device=inputs_embeds.device)             encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_ma...

[View in documentation](modeling_pop2piano.py_docs.md)

### `encoder_hidden_shape`

Occurrences: 2

Context: ...gth, _ = encoder_hidden_states.size()             encoder_hidden_shape = (encoder_batch_size, encoder_sequence_length)  ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `encoder_hidden_states`

Occurrences: 10

Context: ...on_mask=None,         position_bias=None,         encoder_hidden_states=None,         encoder_attention_mask=None,       ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 1

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_pop2piano.py_docs.md)

### `encoder_outputs`

Occurrences: 15

Context: ..._mask: Optional[torch.BoolTensor] = None,         encoder_outputs: Optional[tuple[tuple[torch.Tensor]]] = None,    ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...ates is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_states.size()             enc...

[View in documentation](modeling_pop2piano.py_docs.md)

### `err_msg_prefix`

Occurrences: 6

Context: ...t None and inputs_embeds is not None:             err_msg_prefix = "decoder_" if self.is_decoder else ""          ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `feature_token`

Occurrences: 1

Context: ...       The generation is used to get the composer-feature_token pair.             attention_mask (``, *optional*)...

[View in documentation](modeling_pop2piano.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modeling_pop2piano.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ....num_layers)             ]         )         self.final_layer_norm = Pop2PianoLayerNorm(config.d_model, eps=config.l...

[View in documentation](modeling_pop2piano.py_docs.md)

### `flex_attention`

Occurrences: 3

Context: ...lex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_pop2piano.py_docs.md)

### `forward`

Occurrences: 15

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         # Pop2Piano uses a ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `forwarded_states`

Occurrences: 4

Context: ...e)      def forward(self, hidden_states):         forwarded_states = self.layer_norm(hidden_states)         forwarde...

[View in documentation](modeling_pop2piano.py_docs.md)

### `full_like`

Occurrences: 1

Context: ...in(             relative_position_if_large, torch.full_like(relative_position_if_large, num_buckets - 1)     ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `generate`

Occurrences: 8

Context: ...# In case the provided `attention` mask is 2D, we generate a causal mask here (4D).         causal_mask = se...

[View in documentation](modeling_pop2piano.py_docs.md)

### `generate_config`

Occurrences: 1

Context: ...wargs:                 Ad hoc parametrization of `generate_config` and/or additional model-specific kwargs that wil...

[View in documentation](modeling_pop2piano.py_docs.md)

### `generation_config`

Occurrences: 25

Context: ...torch.FloatTensor,         composer: str,         generation_config: GenerationConfig,         attention_mask: Option...

[View in documentation](modeling_pop2piano.py_docs.md)

### `generation_strategies`

Occurrences: 1

Context: ... code examples, check out the [following guide](./generation_strategies).          </Tip>          Parameters:           ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `get_encoder`

Occurrences: 1

Context: ...der.set_input_embeddings(new_embeddings)      def get_encoder(self):         return self.encoder      def get_m...

[View in documentation](modeling_pop2piano.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.shared      def set_in...

[View in documentation](modeling_pop2piano.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt make_flex_block_causal_mask   logger = logging.get_logger(__name__)  _load_pop2piano_layer_norm = True  try...

[View in documentation](modeling_pop2piano.py_docs.md)

### `get_max_cache_shape`

Occurrences: 1

Context: ...ache:             target_length = past_key_values.get_max_cache_shape()         else:             target_length = (    ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `get_mel_conditioner_outputs`

Occurrences: 2

Context: ...coder(self):         return self.encoder      def get_mel_conditioner_outputs(         self,         input_features: torch.Floa...

[View in documentation](modeling_pop2piano.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modeling_pop2piano.py_docs.md)

### `gradient_checkpointing`

Occurrences: 4

Context: ...ttention_num_buckets, self.n_heads)          self.gradient_checkpointing = False      @staticmethod     def _relative_posi...

[View in documentation](modeling_pop2piano.py_docs.md)

### `has_relative_attention_bias`

Occurrences: 14

Context: ...   self,         config: Pop2PianoConfig,         has_relative_attention_bias=False,         layer_idx: Optional[int] = None,  ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `hidden_gelu`

Occurrences: 2

Context: ...n]      def forward(self, hidden_states):         hidden_gelu = self.act(self.wi_0(hidden_states))         hidd...

[View in documentation](modeling_pop2piano.py_docs.md)

### `hidden_linear`

Occurrences: 2

Context: ...gelu = self.act(self.wi_0(hidden_states))         hidden_linear = self.wi_1(hidden_states)         hidden_states ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...PianoLayerNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """         Construct a layer...

[View in documentation](modeling_pop2piano.py_docs.md)

### `hidden_states`

Occurrences: 92

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         # Pop2Piano uses a layer_norm which onl...

[View in documentation](modeling_pop2piano.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...not None:             loss_fct = CrossEntropyLoss(ignore_index=-100)             loss = loss_fct(lm_logits.view(...

[View in documentation](modeling_pop2piano.py_docs.md)

### `index_shifted`

Occurrences: 2

Context: ... feature, index_value, embedding_offset):         index_shifted = index_value - embedding_offset         composer...

[View in documentation](modeling_pop2piano.py_docs.md)

### `index_value`

Occurrences: 3

Context: ...m=config.d_model)      def forward(self, feature, index_value, embedding_offset):         index_shifted = index...

[View in documentation](modeling_pop2piano.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...neration import GenerationConfig  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_pop2piano.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ...alize the weights"""         factor = self.config.initializer_factor  # Used for testing weights initialization       ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `inner_dim`

Occurrences: 6

Context: ...  self.dropout = config.dropout_rate         self.inner_dim = self.n_heads * self.key_value_proj_dim         ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `input_features`

Occurrences: 23

Context: ...et_mel_conditioner_outputs(         self,         input_features: torch.FloatTensor,         composer: str,       ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `input_ids`

Occurrences: 19

Context: ... ((d_model) ** -0.5))      def _shift_right(self, input_ids):         decoder_start_token_id = self.config.de...

[View in documentation](modeling_pop2piano.py_docs.md)

### `input_shape`

Occurrences: 4

Context: ...)         elif input_ids is not None:             input_shape = input_ids.size()             input_ids = input_...

[View in documentation](modeling_pop2piano.py_docs.md)

### `input_tensor`

Occurrences: 5

Context: ...n_mask: Union[torch.Tensor, "BlockMask"],         input_tensor: torch.Tensor,         cache_position: torch.Tens...

[View in documentation](modeling_pop2piano.py_docs.md)

### `inputs_embeds`

Occurrences: 28

Context: ...one,         encoder_attention_mask=None,         inputs_embeds=None,         past_key_values=None,         use_c...

[View in documentation](modeling_pop2piano.py_docs.md)

### `invert_attention_mask`

Occurrences: 1

Context: ...           encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_mask)         else:            ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...  # For SDPA, when possible, we will rely on its `is_causal` argument instead of its `attn_mask` argument, in...

[View in documentation](modeling_pop2piano.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...         using_compilable_cache = past_key_values.is_compileable if past_key_values is not None else False        ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ...s a cross-attention layer for the decoder         is_cross_attention = key_value_states is not None          query_sta...

[View in documentation](modeling_pop2piano.py_docs.md)

### `is_decoder`

Occurrences: 22

Context: ...e,     ):         super().__init__()         self.is_decoder = config.is_decoder         self.has_relative_att...

[View in documentation](modeling_pop2piano.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...ey_values is None:                 if self.config.is_encoder_decoder:                     past_key_values = EncoderDec...

[View in documentation](modeling_pop2piano.py_docs.md)

### `is_gated_act`

Occurrences: 1

Context: ...ig):         super().__init__()         if config.is_gated_act:             self.DenseReluDense = Pop2PianoDense...

[View in documentation](modeling_pop2piano.py_docs.md)

### `is_small`

Occurrences: 2

Context: ...ions         max_exact = num_buckets // 2         is_small = relative_position < max_exact          # The ot...

[View in documentation](modeling_pop2piano.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ...TrainedModel from ...utils import auto_docstring, is_torch_flex_attn_available, is_torchdynamo_compiling, logging from .configur...

[View in documentation](modeling_pop2piano.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 2

Context: ...ort auto_docstring, is_torch_flex_attn_available, is_torchdynamo_compiling, logging from .configuration_pop2piano import Pop...

[View in documentation](modeling_pop2piano.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...y_values_length=past_seen_tokens,                 is_training=self.training,             ):                 ret...

[View in documentation](modeling_pop2piano.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ... used. Otherwise we'll get `DynamicCache`         is_updated = False         if isinstance(past_key_values, En...

[View in documentation](modeling_pop2piano.py_docs.md)

### `key_length`

Occurrences: 12

Context: ...buckets      def compute_bias(self, query_length, key_length, device=None, cache_position=None):         """Co...

[View in documentation](modeling_pop2piano.py_docs.md)

### `key_states`

Occurrences: 10

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_pop2piano.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_pop2piano.py_docs.md)

### `key_value_proj_dim`

Occurrences: 8

Context: ...       self.d_model = config.d_model         self.key_value_proj_dim = config.d_kv         self.n_heads = config.num_h...

[View in documentation](modeling_pop2piano.py_docs.md)

### `key_value_states`

Occurrences: 10

Context: ...        hidden_states,         mask=None,         key_value_states=None,         position_bias=None,         past_ke...

[View in documentation](modeling_pop2piano.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_pop2piano.py_docs.md)

### `layer_idx`

Occurrences: 23

Context: ...       has_relative_attention_bias=False,         layer_idx: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_pop2piano.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...tes = self.dropout(inputs_embeds)          for i, layer_module in enumerate(self.block):             if output_h...

[View in documentation](modeling_pop2piano.py_docs.md)

### `layer_norm`

Occurrences: 7

Context: ...(self, hidden_states):         # Pop2Piano uses a layer_norm which only scales and doesn't shift, which is als...

[View in documentation](modeling_pop2piano.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ...m = Pop2PianoLayerNorm(config.d_model, eps=config.layer_norm_epsilon)         self.dropout = nn.Dropout(config.dropout...

[View in documentation](modeling_pop2piano.py_docs.md)

### `layer_output`

Occurrences: 2

Context: ... cache_position=cache_position,         )         layer_output = hidden_states + self.dropout(attention_output[0...

[View in documentation](modeling_pop2piano.py_docs.md)

### `layer_outputs`

Occurrences: 7

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states,   ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...std=factor * 1.0)             if hasattr(module, "lm_head"):                 init.normal_(module.lm_head.we...

[View in documentation](modeling_pop2piano.py_docs.md)

### `lm_logits`

Occurrences: 5

Context: ...sequence_output * (self.model_dim**-0.5)          lm_logits = self.lm_head(sequence_output)          loss = N...

[View in documentation](modeling_pop2piano.py_docs.md)

### `loss_fct`

Occurrences: 2

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss(ignore_index=-100)            ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `make_flex_block_causal_mask`

Occurrences: 2

Context: ...k      from ...integrations.flex_attention import make_flex_block_causal_mask   logger = logging.get_logger(__name__)  _load_po...

[View in documentation](modeling_pop2piano.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_pop2piano.py_docs.md)

### `mask_seq_length`

Occurrences: 2

Context: ...e calculated via length of past cache             mask_seq_length = past_key_values_length + seq_length            ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...mask_length] = causal_mask[:, :, :, :mask_length].masked_fill(                     padding_mask, min_dtype     ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...abels by `pad_token_id`         shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)         ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `math`

Occurrences: 2

Context: ...""PyTorch Pop2Piano model."""  import copy import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `max_distance`

Occurrences: 7

Context: ...ive_position, bidirectional=True, num_buckets=32, max_distance=128):         """         Adapted from Mesh Tenso...

[View in documentation](modeling_pop2piano.py_docs.md)

### `max_exact`

Occurrences: 6

Context: ...ets are for exact increments in positions         max_exact = num_buckets // 2         is_small = relative_po...

[View in documentation](modeling_pop2piano.py_docs.md)

### `mel_conditioner`

Occurrences: 3

Context: ...(config.vocab_size, config.d_model)          self.mel_conditioner = Pop2PianoConcatEmbeddingToMel(config)          ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `memory_position`

Occurrences: 3

Context: ...tion. The relative position is defined as         memory_position - query_position, i.e. the distance in tokens fro...

[View in documentation](modeling_pop2piano.py_docs.md)

### `mesh_tensorflow`

Occurrences: 1

Context: ...esh/blob/0cb87fe07da627bf0b7e60475d59f95ed6b5be3d/mesh_tensorflow/transformer/transformer_layers.py#L593          T...

[View in documentation](modeling_pop2piano.py_docs.md)

### `min_dtype`

Occurrences: 5

Context: ...hub.com/pytorch/pytorch/issues/110213             min_dtype = torch.finfo(dtype).min             causal_mask ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `model_dim`

Occurrences: 2

Context: ...config)         self.config = config         self.model_dim = config.d_model          self.shared = nn.Embedd...

[View in documentation](modeling_pop2piano.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_la...

[View in documentation](modeling_pop2piano.py_docs.md)

### `modeling_gptj`

Occurrences: 2

Context: ...    )      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_cau...

[View in documentation](modeling_pop2piano.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_pop2piano.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, BaseModelOutputWithPastAn...

[View in documentation](modeling_pop2piano.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...thPastAndCrossAttentions, Seq2SeqLMOutput from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_pop2piano.py_docs.md)

### `n_heads`

Occurrences: 10

Context: ...elf.key_value_proj_dim = config.d_kv         self.n_heads = config.num_heads         self.dropout = config....

[View in documentation](modeling_pop2piano.py_docs.md)

### `new_embeddings`

Occurrences: 6

Context: ...put_embeddings     def set_input_embeddings(self, new_embeddings):         self.embed_tokens = new_embeddings     ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...         )          shifted_input_ids = input_ids.new_zeros(input_ids.shape)         shifted_input_ids[..., 1...

[View in documentation](modeling_pop2piano.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ..."]     _keep_in_fp32_modules = ["wo"]      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_pop2piano.py_docs.md)

### `normed_hidden_states`

Occurrences: 4

Context: ...alse,         cache_position=None,     ):         normed_hidden_states = self.layer_norm(hidden_states)         attentio...

[View in documentation](modeling_pop2piano.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...parameters to generate(), e.g. `.generate(inputs, num_beams=4, do_sample=True)`. For an overview of generatio...

[View in documentation](modeling_pop2piano.py_docs.md)

### `num_buckets`

Occurrences: 9

Context: ...ion_bucket(relative_position, bidirectional=True, num_buckets=32, max_distance=128):         """         Adapte...

[View in documentation](modeling_pop2piano.py_docs.md)

### `num_decoder_layers`

Occurrences: 1

Context: ...= True         decoder_config.num_layers = config.num_decoder_layers         self.decoder = Pop2PianoStack(decoder_con...

[View in documentation](modeling_pop2piano.py_docs.md)

### `num_embeddings`

Occurrences: 1

Context: ....__init__()         self.embedding = nn.Embedding(num_embeddings=config.composer_vocab_size, embedding_dim=config....

[View in documentation](modeling_pop2piano.py_docs.md)

### `num_heads`

Occurrences: 5

Context: ...j_dim = config.d_kv         self.n_heads = config.num_heads         self.dropout = config.dropout_rate       ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...ayer_idx=i)                 for i in range(config.num_layers)             ]         )         self.final_layer...

[View in documentation](modeling_pop2piano.py_docs.md)

### `output_attentions`

Occurrences: 33

Context: ...ery_length=None,         use_cache=False,         output_attentions=False,         cache_position=None,     ):       ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `output_hidden_states`

Occurrences: 13

Context: ...che=None,         output_attentions=None,         output_hidden_states=None,         return_dict=None,         cache_pos...

[View in documentation](modeling_pop2piano.py_docs.md)

### `output_modalities`

Occurrences: 1

Context: ...oConfig     base_model_prefix = "transformer"     output_modalities = "audio"     supports_gradient_checkpointing = T...

[View in documentation](modeling_pop2piano.py_docs.md)

### `pad_token_id`

Occurrences: 8

Context: ...n_id = self.config.decoder_start_token_id         pad_token_id = self.config.pad_token_id          if decoder_st...

[View in documentation](modeling_pop2piano.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modeling_pop2piano.py_docs.md)

### `past_key_values`

Occurrences: 49

Context: ..._states=None,         position_bias=None,         past_key_values=None,         query_length=None,         use_cach...

[View in documentation](modeling_pop2piano.py_docs.md)

### `past_key_values_length`

Occurrences: 5

Context: ...place             past_key_values = None          past_key_values_length = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_pop2piano.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...il         # to infer the attention mask.         past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_pop2piano.py_docs.md)

### `position_bias`

Occurrences: 24

Context: ...mask=None,         key_value_states=None,         position_bias=None,         past_key_values=None,         query...

[View in documentation](modeling_pop2piano.py_docs.md)

### `position_bias_masked`

Occurrences: 2

Context: ...ition_bias = position_bias + causal_mask          position_bias_masked = position_bias         scores += position_bias_m...

[View in documentation](modeling_pop2piano.py_docs.md)

### `post_init`

Occurrences: 2

Context: ...e weights and apply final processing         self.post_init()         self.gradient_checkpointing = False    ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `prepare_decoder_input_ids_from_labels`

Occurrences: 1

Context: ..._config,             **kwargs,         )      def prepare_decoder_input_ids_from_labels(self, labels: torch.Tensor):         return self....

[View in documentation](modeling_pop2piano.py_docs.md)

### `query_length`

Occurrences: 15

Context: ...turn relative_buckets      def compute_bias(self, query_length, key_length, device=None, cache_position=None):  ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `query_position`

Occurrences: 1

Context: ... position is defined as         memory_position - query_position, i.e. the distance in tokens from the attending p...

[View in documentation](modeling_pop2piano.py_docs.md)

### `query_states`

Occurrences: 5

Context: ...attention = key_value_states is not None          query_states = self.q(hidden_states)         query_states = qu...

[View in documentation](modeling_pop2piano.py_docs.md)

### `real_seq_length`

Occurrences: 2

Context: ...eal length of queries (aka with past)             real_seq_length = query_length if query_length is not None else c...

[View in documentation](modeling_pop2piano.py_docs.md)

### `relative_attention_bias`

Occurrences: 4

Context: ...elf.has_relative_attention_bias:             self.relative_attention_bias = nn.Embedding(self.relative_attention_num_bucket...

[View in documentation](modeling_pop2piano.py_docs.md)

### `relative_attention_max_distance`

Occurrences: 3

Context: ...onfig.relative_attention_num_buckets         self.relative_attention_max_distance = config.relative_attention_max_distance         ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `relative_attention_num_buckets`

Occurrences: 4

Context: ...n_bias = has_relative_attention_bias         self.relative_attention_num_buckets = config.relative_attention_num_buckets         s...

[View in documentation](modeling_pop2piano.py_docs.md)

### `relative_buckets`

Occurrences: 4

Context: ...in the range [0, num_buckets)         """         relative_buckets = 0         if bidirectional:             num_buc...

[View in documentation](modeling_pop2piano.py_docs.md)

### `relative_position`

Occurrences: 16

Context: ...  @staticmethod     def _relative_position_bucket(relative_position, bidirectional=True, num_buckets=32, max_distance...

[View in documentation](modeling_pop2piano.py_docs.md)

### `relative_position_bucket`

Occurrences: 2

Context: ...ition  # shape (query_length, key_length)         relative_position_bucket = self._relative_position_bucket(             rel...

[View in documentation](modeling_pop2piano.py_docs.md)

### `relative_position_if_large`

Occurrences: 5

Context: ...gger bins in positions up to max_distance         relative_position_if_large = max_exact + (             torch.log(relative_po...

[View in documentation](modeling_pop2piano.py_docs.md)

### `relative_positions`

Occurrences: 1

Context: ...e_position and larger buckets for larger absolute relative_positions. All relative         positions >=max_distance ma...

[View in documentation](modeling_pop2piano.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ... self.training:                     position_bias.requires_grad = True             else:                 position...

[View in documentation](modeling_pop2piano.py_docs.md)

### `return_dict`

Occurrences: 16

Context: ...e=False,         output_attentions=False,         return_dict=True,         cache_position=None,     ):        ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `return_dict_in_generate`

Occurrences: 2

Context: ...`torch.LongTensor`: A [`~utils.ModelOutput`] (if `return_dict_in_generate=True`             or when `config.return_dict_in_...

[View in documentation](modeling_pop2piano.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...      # using left padding. This is required by F.scaled_dot_product_attention memory-efficient attention path.             # De...

[View in documentation](modeling_pop2piano.py_docs.md)

### `self_attention_cache`

Occurrences: 2

Context: ...           curr_past_key_values = past_key_values.self_attention_cache         else:             curr_past_key_values = ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...True,         cache_position=None,     ):         self_attention_outputs = self.layer[0](             hidden_states,      ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `seq_length`

Occurrences: 11

Context: ...tes).         """         # Input is (batch_size, seq_length, dim)         # Mask is (batch_size, 1, 1, key_le...

[View in documentation](modeling_pop2piano.py_docs.md)

### `sequence_length`

Occurrences: 11

Context: ... None          dtype = input_tensor.dtype         sequence_length = input_tensor.shape[1]         if using_compilab...

[View in documentation](modeling_pop2piano.py_docs.md)

### `sequence_output`

Occurrences: 4

Context: ...cache_position=cache_position,         )          sequence_output = decoder_outputs[0]          if self.config.tie_...

[View in documentation](modeling_pop2piano.py_docs.md)

### `set_input_embeddings`

Occurrences: 5

Context: ...d from transformers.models.t5.modeling_t5.T5Stack.set_input_embeddings     def set_input_embeddings(self, new_embeddings...

[View in documentation](modeling_pop2piano.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ... set to the pad_token_id."             )          shifted_input_ids = input_ids.new_zeros(input_ids.shape)         sh...

[View in documentation](modeling_pop2piano.py_docs.md)

### `shifting`

Occurrences: 1

Context: ...ds is None:             # get decoder inputs from shifting lm labels to the right             decoder_input_...

[View in documentation](modeling_pop2piano.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ..."transformer"     output_modalities = "audio"     supports_gradient_checkpointing = True      _can_compile_fullgraph = False     _n...

[View in documentation](modeling_pop2piano.py_docs.md)

### `target_length`

Occurrences: 8

Context: ...1]         if using_compilable_cache:             target_length = past_key_values.get_max_cache_shape()         e...

[View in documentation](modeling_pop2piano.py_docs.md)

### `target_sequence_length`

Occurrences: 2

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):             Indices of decoder in...

[View in documentation](modeling_pop2piano.py_docs.md)

### `tie_word_embeddings`

Occurrences: 1

Context: ...tput = decoder_outputs[0]          if self.config.tie_word_embeddings:             sequence_output = sequence_output * ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `torch`

Occurrences: 96

Context: ...t math from typing import Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_pop2piano.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss  from transformers.genera...

[View in documentation](modeling_pop2piano.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 1

Context: ...fig   if is_torch_flex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_pop2piano.py_docs.md)

### `transformer_layers`

Occurrences: 1

Context: ...e60475d59f95ed6b5be3d/mesh_tensorflow/transformer/transformer_layers.py#L593          Translate relative position to a...

[View in documentation](modeling_pop2piano.py_docs.md)

### `transformers.generation`

Occurrences: 1

Context: ...rt nn from torch.nn import CrossEntropyLoss  from transformers.generation import GenerationConfig  from ... import initiali...

[View in documentation](modeling_pop2piano.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 1

Context: ... causal_mask      @staticmethod     # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position     def _prepare_4d_causal_attention_mask_with_ca...

[View in documentation](modeling_pop2piano.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask`

Occurrences: 1

Context: ...ll_cross_attentions,         )      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_causal_mask(         self,       ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `transformers.models.t5.modeling_t5.T5Attention`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.t5.modeling_t5.T5Attention with T5->Pop2Piano,t5->pop2piano class Pop2PianoA...

[View in documentation](modeling_pop2piano.py_docs.md)

### `transformers.models.t5.modeling_t5.T5Block`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.t5.modeling_t5.T5Block with T5->Pop2Piano,t5->pop2piano class Pop2PianoB...

[View in documentation](modeling_pop2piano.py_docs.md)

### `transformers.models.t5.modeling_t5.T5DenseActDense`

Occurrences: 1

Context: ...Pop2PianoLayerNorm = FusedRMSNorm   # Copied from transformers.models.t5.modeling_t5.T5DenseActDense with T5->Pop2Piano,t5->pop2piano class Pop2PianoD...

[View in documentation](modeling_pop2piano.py_docs.md)

### `transformers.models.t5.modeling_t5.T5DenseGatedActDense`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.t5.modeling_t5.T5DenseGatedActDense with T5->Pop2Piano class Pop2PianoDenseGatedActDe...

[View in documentation](modeling_pop2piano.py_docs.md)

### `transformers.models.t5.modeling_t5.T5LayerCrossAttention`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.t5.modeling_t5.T5LayerCrossAttention with T5->Pop2Piano,t5->pop2piano class Pop2PianoL...

[View in documentation](modeling_pop2piano.py_docs.md)

### `transformers.models.t5.modeling_t5.T5LayerFF`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.t5.modeling_t5.T5LayerFF with T5->Pop2Piano class Pop2PianoLayerFF(nn.Modu...

[View in documentation](modeling_pop2piano.py_docs.md)

### `transformers.models.t5.modeling_t5.T5LayerNorm`

Occurrences: 1

Context: ...ling back to Pop2PianoLayerNorm")   # Copied from transformers.models.t5.modeling_t5.T5LayerNorm with T5->Pop2Piano class Pop2PianoLayerNorm(nn.Mo...

[View in documentation](modeling_pop2piano.py_docs.md)

### `transformers.models.t5.modeling_t5.T5LayerSelfAttention`

Occurrences: 1

Context: ..._weights,)         return outputs   # Copied from transformers.models.t5.modeling_t5.T5LayerSelfAttention with T5->Pop2Piano,t5->pop2piano class Pop2PianoL...

[View in documentation](modeling_pop2piano.py_docs.md)

### `transformers.models.t5.modeling_t5.T5Stack.__init__`

Occurrences: 1

Context: ...tack(Pop2PianoPreTrainedModel):     # Copied from transformers.models.t5.modeling_t5.T5Stack.__init__ with T5->Pop2Piano,t5->pop2piano     def __init__...

[View in documentation](modeling_pop2piano.py_docs.md)

### `transformers.models.t5.modeling_t5.T5Stack.set_input_embeddings`

Occurrences: 1

Context: ...gradient_checkpointing = False      # Copied from transformers.models.t5.modeling_t5.T5Stack.set_input_embeddings     def set_input_embeddings(self, new_embeddings...

[View in documentation](modeling_pop2piano.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...s = nn.functional.softmax(scores.float(), dim=-1).type_as(scores)         attn_weights = nn.functional.drop...

[View in documentation](modeling_pop2piano.py_docs.md)

### `typing`

Occurrences: 1

Context: ...Pop2Piano model."""  import copy import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_pop2piano.py_docs.md)

### `use_cache`

Occurrences: 34

Context: ...y_values=None,         query_length=None,         use_cache=False,         output_attentions=False,         c...

[View in documentation](modeling_pop2piano.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_pop2piano.py_docs.md)

### `using_compilable_cache`

Occurrences: 3

Context: ...h() if past_key_values is not None else 0         using_compilable_cache = past_key_values.is_compileable if past_key_valu...

[View in documentation](modeling_pop2piano.py_docs.md)

### `value_states`

Occurrences: 9

Context: ... generated id, we can subsequently re-use all key/value_states from cache                 curr_past_key_values =...

[View in documentation](modeling_pop2piano.py_docs.md)

### `variance_epsilon`

Occurrences: 2

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_pop2piano.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...          self.embed_tokens = nn.Embedding(config.vocab_size, config.d_model)         self.is_decoder = config...

[View in documentation](modeling_pop2piano.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...x is None and self.is_decoder:             logger.warning_once(                 f"Instantiating a decoder {self....

[View in documentation](modeling_pop2piano.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...ve_position = -torch.min(relative_position, torch.zeros_like(relative_position))         # now relative_positi...

[View in documentation](modeling_pop2piano.py_docs.md)

