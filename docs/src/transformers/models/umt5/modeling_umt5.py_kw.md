# Keywords: modeling_umt5.py

**File**: `src/transformers/models/umt5/modeling_umt5.py`
**Keywords extracted**: 308

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_umt5.py_docs.md)

### `AttentionMaskConverter`

Occurrences: 3

Context: ...tionMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_umt5.py_docs.md)

### `AutoTokenizer`

Occurrences: 22

Context: ...ython     >>> from transformers import UMT5Model, AutoTokenizer      >>> model = UMT5Model.from_pretrained("googl...

[View in documentation](modeling_umt5.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_umt5.py_docs.md)

### `BartModel`

Occurrences: 2

Context: ...          # Copied from models.bart.modeling_bart.BartModel.forward different to other models, T5 automatical...

[View in documentation](modeling_umt5.py_docs.md)

### `BaseModelOutput`

Occurrences: 8

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modeling_umt5.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 2

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,     Seq2SeqLMOutput,     Seq2SeqModelOutput,    ...

[View in documentation](modeling_umt5.py_docs.md)

### `BlockMask`

Occurrences: 2

Context: ...    from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_attention import m...

[View in documentation](modeling_umt5.py_docs.md)

### `BoolTensor`

Occurrences: 7

Context: ...e,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         encoder_outputs: Optional[tuple[...

[View in documentation](modeling_umt5.py_docs.md)

### `Cache`

Occurrences: 5

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_umt5.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 5

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_umt5.py_docs.md)

### `DenseReluDense`

Occurrences: 3

Context: ...         if config.is_gated_act:             self.DenseReluDense = UMT5DenseGatedActDense(config)         else:   ...

[View in documentation](modeling_umt5.py_docs.md)

### `DynamicCache`

Occurrences: 5

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_umt5.py_docs.md)

### `EncDecAttention`

Occurrences: 4

Context: ... = None):         super().__init__()         self.EncDecAttention = UMT5Attention(config, has_relative_attention_bi...

[View in documentation](modeling_umt5.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 5

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_umt5.py_docs.md)

### `FloatTensor`

Occurrences: 17

Context: ...r] = None,         attention_mask: Optional[torch.FloatTensor] = None,         decoder_input_ids: Optional[torc...

[View in documentation](modeling_umt5.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import Attention...

[View in documentation](modeling_umt5.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ntionMaskConverter from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_umt5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ight 2023 Mesh TensorFlow authors, T5 Authors and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_umt5.py_docs.md)

### `LongTensor`

Occurrences: 29

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.F...

[View in documentation](modeling_umt5.py_docs.md)

### `Mesh`

Occurrences: 5

Context: ...# coding=utf-8 # Copyright 2023 Mesh TensorFlow authors, T5 Authors and HuggingFace In...

[View in documentation](modeling_umt5.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...coder = config.is_decoder         self.layer = nn.ModuleList()         self.layer.append(UMT5LayerSelfAttentio...

[View in documentation](modeling_umt5.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ... and inputs_embeds is not None:             raise NotImplementedError(                 f"Passing input embeddings is cu...

[View in documentation](modeling_umt5.py_docs.md)

### `Optional`

Occurrences: 74

Context: ...l."""  import copy import math from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_umt5.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import (     DUMMY_INPUTS,     DUMM...

[View in documentation](modeling_umt5.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 20

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_umt5.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch UMT5 model."""  import copy import math from typi...

[View in documentation](modeling_umt5.py_docs.md)

### `SelfAttention`

Occurrences: 2

Context: ... = None):         super().__init__()         self.SelfAttention = UMT5Attention(config, has_relative_attention_bi...

[View in documentation](modeling_umt5.py_docs.md)

### `TensorFlow`

Occurrences: 4

Context: ...# coding=utf-8 # Copyright 2023 Mesh TensorFlow authors, T5 Authors and HuggingFace Inc. team. # ...

[View in documentation](modeling_umt5.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...lOutput,     Seq2SeqSequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_umt5.py_docs.md)

### `UMT5Attention`

Occurrences: 4

Context: ...rded_states)         return hidden_states   class UMT5Attention(nn.Module):     """     T5's attention using rela...

[View in documentation](modeling_umt5.py_docs.md)

### `UMT5Block`

Occurrences: 3

Context: ... if we output them         return outputs   class UMT5Block(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_umt5.py_docs.md)

### `UMT5ClassificationHead`

Occurrences: 3

Context: ...eling_t5.T5ClassificationHead with T5->UMT5 class UMT5ClassificationHead(nn.Module):     """Head for sentence-level classi...

[View in documentation](modeling_umt5.py_docs.md)

### `UMT5Config`

Occurrences: 10

Context: ...g,     logging, ) from .configuration_umt5 import UMT5Config   if is_torch_flex_attn_available():     from tor...

[View in documentation](modeling_umt5.py_docs.md)

### `UMT5DenseActDense`

Occurrences: 3

Context: ...5.modeling_t5.T5DenseActDense with T5->UMT5 class UMT5DenseActDense(nn.Module):     def __init__(self, config: UMT5Co...

[View in documentation](modeling_umt5.py_docs.md)

### `UMT5DenseGatedActDense`

Occurrences: 3

Context: ...eling_t5.T5DenseGatedActDense with T5->UMT5 class UMT5DenseGatedActDense(nn.Module):     def __init__(self, config: UMT5Co...

[View in documentation](modeling_umt5.py_docs.md)

### `UMT5EncoderModel`

Occurrences: 8

Context: ...    UMT5ForConditionalGeneration,                 UMT5EncoderModel,                 UMT5ForQuestionAnswering,       ...

[View in documentation](modeling_umt5.py_docs.md)

### `UMT5ForConditionalGeneration`

Occurrences: 8

Context: ...     (                 UMT5Model,                 UMT5ForConditionalGeneration,                 UMT5EncoderModel,               ...

[View in documentation](modeling_umt5.py_docs.md)

### `UMT5ForQuestionAnswering`

Occurrences: 3

Context: ...                UMT5EncoderModel,                 UMT5ForQuestionAnswering,             ),         ):             # Mesh Ten...

[View in documentation](modeling_umt5.py_docs.md)

### `UMT5ForSequenceClassification`

Occurrences: 2

Context: ... output) e.g. for GLUE     tasks.     """ ) class UMT5ForSequenceClassification(UMT5PreTrainedModel):     _keys_to_ignore_on_load...

[View in documentation](modeling_umt5.py_docs.md)

### `UMT5ForTokenClassification`

Occurrences: 3

Context: ....qa_outputs.bias)         elif isinstance(module, UMT5ForTokenClassification):             if hasattr(module, "classifier"):  ...

[View in documentation](modeling_umt5.py_docs.md)

### `UMT5LayerCrossAttention`

Occurrences: 2

Context: ... if we output them         return outputs   class UMT5LayerCrossAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_umt5.py_docs.md)

### `UMT5LayerFF`

Occurrences: 2

Context: ...dels.t5.modeling_t5.T5LayerFF with T5->UMT5 class UMT5LayerFF(nn.Module):     def __init__(self, config: UMT5Co...

[View in documentation](modeling_umt5.py_docs.md)

### `UMT5LayerNorm`

Occurrences: 6

Context: ...ls.t5.modeling_t5.T5LayerNorm with T5->UMT5 class UMT5LayerNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_umt5.py_docs.md)

### `UMT5LayerSelfAttention`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class UMT5LayerSelfAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_umt5.py_docs.md)

### `UMT5Model`

Occurrences: 9

Context: ...            module,             (                 UMT5Model,                 UMT5ForConditionalGeneration,   ...

[View in documentation](modeling_umt5.py_docs.md)

### `UMT5PreTrainedModel`

Occurrences: 9

Context: ...     return hidden_states   @auto_docstring class UMT5PreTrainedModel(PreTrainedModel):     config: UMT5Config     base...

[View in documentation](modeling_umt5.py_docs.md)

### `UMT5Stack`

Occurrences: 8

Context: ...ken_id)          return shifted_input_ids   class UMT5Stack(UMT5PreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_umt5.py_docs.md)

### `ValueError`

Occurrences: 9

Context: ...decoder_start_token_id is None:             raise ValueError(                 "self.model.config.decoder_start...

[View in documentation](modeling_umt5.py_docs.md)

### `__init__`

Occurrences: 34

Context: ... T5->UMT5 class UMT5LayerNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_umt5.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...return dummy_inputs      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_umt5.py_docs.md)

### `_prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 3

Context: ...causal mask here (4D).         causal_mask = self._prepare_4d_causal_attention_mask_with_cache_position(             attention_mask,             sequence...

[View in documentation](modeling_umt5.py_docs.md)

### `_relative_position_bucket`

Occurrences: 2

Context: ..., 2, 1, 3)         return new_projection      def _relative_position_bucket(self, relative_position):         """         Ada...

[View in documentation](modeling_umt5.py_docs.md)

### `_shape`

Occurrences: 1

Context: ...ive_attention_num_buckets, self.n_heads)      def _shape(self, projection: torch.Tensor) -> torch.Tensor: ...

[View in documentation](modeling_umt5.py_docs.md)

### `_shift_right`

Occurrences: 6

Context: ...n=0.0, std=factor * ((d_model) ** -0.5))      def _shift_right(self, input_ids):         decoder_start_token_id ...

[View in documentation](modeling_umt5.py_docs.md)

### `_update_causal_mask`

Occurrences: 3

Context: ...f self.is_decoder:             causal_mask = self._update_causal_mask(                 attention_mask,                 ...

[View in documentation](modeling_umt5.py_docs.md)

### `all_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None         all_c...

[View in documentation](modeling_umt5.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...tions = () if output_attentions else None         all_cross_attentions = () if output_attentions and self.is_decoder els...

[View in documentation](modeling_umt5.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...  encoder_extended_attention_mask = None          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_umt5.py_docs.md)

### `attention_mask`

Occurrences: 66

Context: ... past_key_values: Optional[Cache] = None,         attention_mask: Optional[torch.Tensor] = None,         cache_pos...

[View in documentation](modeling_umt5.py_docs.md)

### `attention_output`

Occurrences: 6

Context: ...n_states = self.layer_norm(hidden_states)         attention_output = self.SelfAttention(             normed_hidden_s...

[View in documentation](modeling_umt5.py_docs.md)

### `attn_mask`

Occurrences: 1

Context: ... rely on its `is_causal` argument instead of its `attn_mask` argument, in         # order to dispatch on Flas...

[View in documentation](modeling_umt5.py_docs.md)

### `attn_output`

Occurrences: 8

Context: ... p=self.dropout, training=self.training)          attn_output = torch.matmul(attn_weights, value_states)       ...

[View in documentation](modeling_umt5.py_docs.md)

### `attn_weights`

Occurrences: 5

Context: ...ch_size, n_heads, seq_length, key_length)         attn_weights = nn.functional.softmax(scores.float(), dim=-1).t...

[View in documentation](modeling_umt5.py_docs.md)

### `auto_docstring`

Occurrences: 14

Context: ...ls import (     DUMMY_INPUTS,     DUMMY_MASK,     auto_docstring,     is_torch_flex_attn_available,     is_torchdy...

[View in documentation](modeling_umt5.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: UMT5Config     base_model_prefix = "transformer"     supports_gradient_checkpointi...

[View in documentation](modeling_umt5.py_docs.md)

### `batch_size`

Occurrences: 36

Context: ...on: Optional[torch.Tensor] = None,     ):         batch_size, seq_length = hidden_states.shape[:2]          # ...

[View in documentation](modeling_umt5.py_docs.md)

### `cache`

Occurrences: 10

Context: ...can subsequently re-use all key/value_states from cache                 curr_past_key_values = past_key_v...

[View in documentation](modeling_umt5.py_docs.md)

### `cache_position`

Occurrences: 41

Context: ...bias(self, query_length, key_length, device=None, cache_position=None):         """Compute binned relative positio...

[View in documentation](modeling_umt5.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_umt5.py_docs.md)

### `causal_mask`

Occurrences: 29

Context: ...       if attention_mask is not None:             causal_mask = attention_mask[:, :, :, : key_states.shape[-2]]...

[View in documentation](modeling_umt5.py_docs.md)

### `clamp_value`

Occurrences: 9

Context: ... torch.finfo(hidden_states.dtype).max             clamp_value = torch.where(torch.isinf(hidden_states).any(), m...

[View in documentation](modeling_umt5.py_docs.md)

### `classification_head`

Occurrences: 2

Context: ...self.transformer = UMT5Model(config)         self.classification_head = UMT5ClassificationHead(config)          # Initi...

[View in documentation](modeling_umt5.py_docs.md)

### `classifier_dropout`

Occurrences: 2

Context: ...model)         self.dropout = nn.Dropout(p=config.classifier_dropout)         self.out_proj = nn.Linear(config.d_model...

[View in documentation](modeling_umt5.py_docs.md)

### `compute_bias`

Occurrences: 2

Context: ...f_large)         return relative_buckets      def compute_bias(self, query_length, key_length, device=None, cach...

[View in documentation](modeling_umt5.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...n_state     ```"""      model_type = "umt5"     # config_class = UMT5Config     _tied_weights_keys = {         "...

[View in documentation](modeling_umt5.py_docs.md)

### `context_position`

Occurrences: 3

Context: ...ce         if cache_position is None:             context_position = torch.arange(query_length, dtype=torch.long, de...

[View in documentation](modeling_umt5.py_docs.md)

### `copy`

Occurrences: 10

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](modeling_umt5.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_umt5.py_docs.md)

### `cross_attentions`

Occurrences: 10

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_states = curr_past_key_values.lay...

[View in documentation](modeling_umt5.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ...p_value)          # Cross-Attention Block         cross_attn_weights = None         do_cross_attention = self.is_decod...

[View in documentation](modeling_umt5.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...e all key/value_states from cache                 curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_umt5.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = encoder_hidden_states if is_cross_attention els...

[View in documentation](modeling_umt5.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     UMT5 Model with a `language modeling` hea...

[View in documentation](modeling_umt5.py_docs.md)

### `d_ff`

Occurrences: 7

Context: ...       self.wi = nn.Linear(config.d_model, config.d_ff, bias=False)         self.wo = nn.Linear(config.d...

[View in documentation](modeling_umt5.py_docs.md)

### `d_kv`

Occurrences: 2

Context: ....d_model         self.key_value_proj_dim = config.d_kv         self.n_heads = config.num_heads         s...

[View in documentation](modeling_umt5.py_docs.md)

### `d_model`

Occurrences: 39

Context: ...r().__init__()         self.wi = nn.Linear(config.d_model, config.d_ff, bias=False)         self.wo = nn.Li...

[View in documentation](modeling_umt5.py_docs.md)

### `decoder_attention_mask`

Occurrences: 14

Context: ...             "input_ids": input_ids,             "decoder_attention_mask": input_mask,         }         return dummy_inpu...

[View in documentation](modeling_umt5.py_docs.md)

### `decoder_attentions`

Occurrences: 5

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_umt5.py_docs.md)

### `decoder_config`

Occurrences: 15

Context: ...self.encoder = UMT5Stack(encoder_config)          decoder_config = copy.deepcopy(config)         decoder_config.is...

[View in documentation](modeling_umt5.py_docs.md)

### `decoder_hidden_states`

Occurrences: 5

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modeling_umt5.py_docs.md)

### `decoder_input_ids`

Occurrences: 51

Context: ...DUMMY_MASK)         dummy_inputs = {             "decoder_input_ids": input_ids,             "input_ids": input_ids, ...

[View in documentation](modeling_umt5.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 16

Context: ...ts_embeds: Optional[torch.Tensor] = None,         decoder_inputs_embeds: Optional[torch.Tensor] = None,         use_cache...

[View in documentation](modeling_umt5.py_docs.md)

### `decoder_outputs`

Occurrences: 21

Context: ...es = encoder_outputs[0]          # Decode         decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modeling_umt5.py_docs.md)

### `decoder_start_token_id`

Occurrences: 5

Context: ...)      def _shift_right(self, input_ids):         decoder_start_token_id = self.config.decoder_start_token_id         pad_...

[View in documentation](modeling_umt5.py_docs.md)

### `dense_act_fn`

Occurrences: 2

Context: ...ig.dropout_rate)         self.act = ACT2FN[config.dense_act_fn]      def forward(self, hidden_states):         h...

[View in documentation](modeling_umt5.py_docs.md)

### `do_cross_attention`

Occurrences: 2

Context: ...n Block         cross_attn_weights = None         do_cross_attention = self.is_decoder and encoder_hidden_states is no...

[View in documentation](modeling_umt5.py_docs.md)

### `dropout_rate`

Occurrences: 7

Context: ...s=False)         self.dropout = nn.Dropout(config.dropout_rate)         self.act = ACT2FN[config.dense_act_fn]  ...

[View in documentation](modeling_umt5.py_docs.md)

### `dummy_inputs`

Occurrences: 3

Context: ...p_in_fp32_modules = ["wo"]      @property     def dummy_inputs(self):         input_ids = torch.tensor(DUMMY_INP...

[View in documentation](modeling_umt5.py_docs.md)

### `embed_tokens`

Occurrences: 11

Context: ...g):         super().__init__(config)         self.embed_tokens = nn.Embedding(config.vocab_size, config.d_model)...

[View in documentation](modeling_umt5.py_docs.md)

### `encoder_attention_mask`

Occurrences: 10

Context: ...None,         encoder_hidden_states=None,         encoder_attention_mask=None,         past_key_values=None,         use_c...

[View in documentation](modeling_umt5.py_docs.md)

### `encoder_attentions`

Occurrences: 5

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )   @auto_doc...

[View in documentation](modeling_umt5.py_docs.md)

### `encoder_batch_size`

Occurrences: 2

Context: ...nd encoder_hidden_states is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_stat...

[View in documentation](modeling_umt5.py_docs.md)

### `encoder_config`

Occurrences: 19

Context: ...dding(config.vocab_size, config.d_model)          encoder_config = copy.deepcopy(config)         encoder_config.is...

[View in documentation](modeling_umt5.py_docs.md)

### `encoder_extended_attention_mask`

Occurrences: 3

Context: ...n_shape, device=inputs_embeds.device)             encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_ma...

[View in documentation](modeling_umt5.py_docs.md)

### `encoder_hidden_shape`

Occurrences: 2

Context: ...gth, _ = encoder_hidden_states.size()             encoder_hidden_shape = (encoder_batch_size, encoder_sequence_length)  ...

[View in documentation](modeling_umt5.py_docs.md)

### `encoder_hidden_states`

Occurrences: 23

Context: ...elf,         hidden_states: torch.Tensor,         encoder_hidden_states: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_umt5.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 5

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_umt5.py_docs.md)

### `encoder_outputs`

Occurrences: 50

Context: ..._mask: Optional[torch.BoolTensor] = None,         encoder_outputs: Optional[tuple[tuple[torch.FloatTensor]]] = None...

[View in documentation](modeling_umt5.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...ates is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_states.size()             enc...

[View in documentation](modeling_umt5.py_docs.md)

### `end_logits`

Occurrences: 8

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_umt5.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_umt5.py_docs.md)

### `end_positions`

Occurrences: 9

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         input...

[View in documentation](modeling_umt5.py_docs.md)

### `eos_mask`

Occurrences: 3

Context: ...  )         sequence_output = outputs[0]          eos_mask = input_ids.eq(self.config.eos_token_id).to(seque...

[View in documentation](modeling_umt5.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...s[0]          eos_mask = input_ids.eq(self.config.eos_token_id).to(sequence_output.device)          if len(torch...

[View in documentation](modeling_umt5.py_docs.md)

### `err_msg_prefix`

Occurrences: 6

Context: ...t None and inputs_embeds is not None:             err_msg_prefix = "decoder_" if self.is_decoder else ""          ...

[View in documentation](modeling_umt5.py_docs.md)

### `fill_value`

Occurrences: 1

Context: ...                (sequence_length, target_length), fill_value=min_dtype, dtype=dtype, device=cache_position.dev...

[View in documentation](modeling_umt5.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ... for i in range(config.num_layers)])         self.final_layer_norm = UMT5LayerNorm(config.d_model, eps=config.layer_...

[View in documentation](modeling_umt5.py_docs.md)

### `flex_attention`

Occurrences: 3

Context: ...lex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_umt5.py_docs.md)

### `forward`

Occurrences: 24

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         # UMT5 uses a layer...

[View in documentation](modeling_umt5.py_docs.md)

### `forwarded_states`

Occurrences: 4

Context: ...e)      def forward(self, hidden_states):         forwarded_states = self.layer_norm(hidden_states)         forwarde...

[View in documentation](modeling_umt5.py_docs.md)

### `from_pretrained`

Occurrences: 12

Context: ...T5Model, AutoTokenizer      >>> model = UMT5Model.from_pretrained("google/umt5-small")     >>> tokenizer = AutoToke...

[View in documentation](modeling_umt5.py_docs.md)

### `full_like`

Occurrences: 1

Context: ...in(             relative_position_if_large, torch.full_like(relative_position_if_large, num_buckets - 1)     ...

[View in documentation](modeling_umt5.py_docs.md)

### `get_encoder`

Occurrences: 8

Context: ...d from transformers.models.t5.modeling_t5.T5Model.get_encoder     def get_encoder(self):         return self.en...

[View in documentation](modeling_umt5.py_docs.md)

### `get_input_embeddings`

Occurrences: 8

Context: ...d from transformers.models.t5.modeling_t5.T5Model.get_input_embeddings     def get_input_embeddings(self):         retur...

[View in documentation](modeling_umt5.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ort make_flex_block_causal_mask  logger = logging.get_logger(__name__)   # Copied from transformers.models.t5....

[View in documentation](modeling_umt5.py_docs.md)

### `get_max_cache_shape`

Occurrences: 1

Context: ...ache:             target_length = past_key_values.get_max_cache_shape()         else:             target_length = (    ...

[View in documentation](modeling_umt5.py_docs.md)

### `get_seq_length`

Occurrences: 3

Context: ...   real_seq_length = seq_length + past_key_values.get_seq_length() if past_key_values is not None else seq_length ...

[View in documentation](modeling_umt5.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...e weights and apply final processing         self.gradient_checkpointing = False         self.post_init()      def set_inp...

[View in documentation](modeling_umt5.py_docs.md)

### `has_relative_attention_bias`

Occurrences: 8

Context: ...ion_bias.     """      def __init__(self, config, has_relative_attention_bias=False, layer_idx: Optional[int] = None):         ...

[View in documentation](modeling_umt5.py_docs.md)

### `hidden_gelu`

Occurrences: 2

Context: ...n]      def forward(self, hidden_states):         hidden_gelu = self.act(self.wi_0(hidden_states))         hidd...

[View in documentation](modeling_umt5.py_docs.md)

### `hidden_linear`

Occurrences: 2

Context: ...gelu = self.act(self.wi_0(hidden_states))         hidden_linear = self.wi_1(hidden_states)         hidden_states ...

[View in documentation](modeling_umt5.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ... UMT5LayerNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """         Construct a layer...

[View in documentation](modeling_umt5.py_docs.md)

### `hidden_state`

Occurrences: 1

Context: ...ut_ids     >>> outputs = model(input_ids)     >>> hidden_state = outputs.last_hidden_state     ```"""      model...

[View in documentation](modeling_umt5.py_docs.md)

### `hidden_states`

Occurrences: 118

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         # UMT5 uses a layer_norm which only sca...

[View in documentation](modeling_umt5.py_docs.md)

### `ignore_index`

Occurrences: 2

Context: ...not None:             loss_fct = CrossEntropyLoss(ignore_index=-100)             # move labels to correct device...

[View in documentation](modeling_umt5.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_umt5.py_docs.md)

### `initialization`

Occurrences: 5

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_umt5.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ...alize the weights"""         factor = self.config.initializer_factor  # Used for testing weights initialization       ...

[View in documentation](modeling_umt5.py_docs.md)

### `inner_dim`

Occurrences: 5

Context: ...  self.dropout = config.dropout_rate         self.inner_dim = self.n_heads * self.key_value_proj_dim         ...

[View in documentation](modeling_umt5.py_docs.md)

### `input_ids`

Occurrences: 83

Context: ...    @property     def dummy_inputs(self):         input_ids = torch.tensor(DUMMY_INPUTS)         input_mask =...

[View in documentation](modeling_umt5.py_docs.md)

### `input_mask`

Occurrences: 2

Context: ...   input_ids = torch.tensor(DUMMY_INPUTS)         input_mask = torch.tensor(DUMMY_MASK)         dummy_inputs =...

[View in documentation](modeling_umt5.py_docs.md)

### `input_shape`

Occurrences: 4

Context: ...)         elif input_ids is not None:             input_shape = input_ids.size()             input_ids = input_...

[View in documentation](modeling_umt5.py_docs.md)

### `input_tensor`

Occurrences: 5

Context: ...n_mask: Union[torch.Tensor, "BlockMask"],         input_tensor: torch.Tensor,         cache_position: torch.Tens...

[View in documentation](modeling_umt5.py_docs.md)

### `inputs_embeds`

Occurrences: 38

Context: ...one,         encoder_attention_mask=None,         inputs_embeds=None,         past_key_values=None,         use_c...

[View in documentation](modeling_umt5.py_docs.md)

### `invert_attention_mask`

Occurrences: 1

Context: ...           encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_mask)         else:            ...

[View in documentation](modeling_umt5.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...  # For SDPA, when possible, we will rely on its `is_causal` argument instead of its `attn_mask` argument, in...

[View in documentation](modeling_umt5.py_docs.md)

### `is_compileable`

Occurrences: 1

Context: ...         using_compilable_cache = past_key_values.is_compileable if past_key_values is not None else False        ...

[View in documentation](modeling_umt5.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ...s a cross-attention layer for the decoder         is_cross_attention = encoder_hidden_states is not None          quer...

[View in documentation](modeling_umt5.py_docs.md)

### `is_decoder`

Occurrences: 25

Context: ... = None):         super().__init__()         self.is_decoder = config.is_decoder         self.has_relative_att...

[View in documentation](modeling_umt5.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...ey_values is None:                 if self.config.is_encoder_decoder:                     past_key_values = EncoderDec...

[View in documentation](modeling_umt5.py_docs.md)

### `is_gated_act`

Occurrences: 1

Context: ...ig):         super().__init__()         if config.is_gated_act:             self.DenseReluDense = UMT5DenseGated...

[View in documentation](modeling_umt5.py_docs.md)

### `is_small`

Occurrences: 2

Context: ...ions         max_exact = num_buckets // 2         is_small = relative_position < max_exact          # The ot...

[View in documentation](modeling_umt5.py_docs.md)

### `is_torch_flex_attn_available`

Occurrences: 2

Context: ...Y_INPUTS,     DUMMY_MASK,     auto_docstring,     is_torch_flex_attn_available,     is_torchdynamo_compiling,     logging, ) fro...

[View in documentation](modeling_umt5.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 2

Context: ..._docstring,     is_torch_flex_attn_available,     is_torchdynamo_compiling,     logging, ) from .configuration_umt5 import U...

[View in documentation](modeling_umt5.py_docs.md)

### `is_training`

Occurrences: 1

Context: ...y_values_length=past_seen_tokens,                 is_training=self.training,             ):                 ret...

[View in documentation](modeling_umt5.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ... used. Otherwise we'll get `DynamicCache`         is_updated = False         if past_key_values is not None an...

[View in documentation](modeling_umt5.py_docs.md)

### `key_length`

Occurrences: 9

Context: ...buckets      def compute_bias(self, query_length, key_length, device=None, cache_position=None):         """Co...

[View in documentation](modeling_umt5.py_docs.md)

### `key_states`

Occurrences: 10

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_umt5.py_docs.md)

### `key_value_length`

Occurrences: 4

Context: ...l 4D mask of shape `(batch_size, 1, query_length, key_value_length)` from a 2D mask of shape         `(batch_size, k...

[View in documentation](modeling_umt5.py_docs.md)

### `key_value_proj_dim`

Occurrences: 9

Context: ...       self.d_model = config.d_model         self.key_value_proj_dim = config.d_kv         self.n_heads = config.num_h...

[View in documentation](modeling_umt5.py_docs.md)

### `last_hidden_state`

Occurrences: 13

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_umt5.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ... decoder_input_ids=decoder_input_ids)         >>> last_hidden_states = outputs.last_hidden_state         ```"""       ...

[View in documentation](modeling_umt5.py_docs.md)

### `layer_idx`

Occurrences: 23

Context: ...(self, config, has_relative_attention_bias=False, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_umt5.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...tes = self.dropout(inputs_embeds)          for i, layer_module in enumerate(self.block):             if output_h...

[View in documentation](modeling_umt5.py_docs.md)

### `layer_norm`

Occurrences: 7

Context: ...rward(self, hidden_states):         # UMT5 uses a layer_norm which only scales and doesn't shift, which is als...

[View in documentation](modeling_umt5.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ...r_norm = UMT5LayerNorm(config.d_model, eps=config.layer_norm_epsilon)         self.dropout = nn.Dropout(config.dropout...

[View in documentation](modeling_umt5.py_docs.md)

### `layer_output`

Occurrences: 2

Context: ... cache_position=cache_position,         )         layer_output = hidden_states + self.dropout(attention_output[0...

[View in documentation](modeling_umt5.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states,   ...

[View in documentation](modeling_umt5.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...std=factor * 1.0)             if hasattr(module, "lm_head") and not self.config.tie_word_embeddings:       ...

[View in documentation](modeling_umt5.py_docs.md)

### `lm_logits`

Occurrences: 6

Context: ...sequence_output * (self.model_dim**-0.5)          lm_logits = self.lm_head(sequence_output)          loss = N...

[View in documentation](modeling_umt5.py_docs.md)

### `log_ratio`

Occurrences: 4

Context: ...gger bins in positions up to max_distance         log_ratio = torch.log(relative_position.float() / max_exact...

[View in documentation](modeling_umt5.py_docs.md)

### `loss_fct`

Occurrences: 14

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss(ignore_index=-100)            ...

[View in documentation](modeling_umt5.py_docs.md)

### `make_flex_block_causal_mask`

Occurrences: 2

Context: ...k      from ...integrations.flex_attention import make_flex_block_causal_mask  logger = logging.get_logger(__name__)   # Copied...

[View in documentation](modeling_umt5.py_docs.md)

### `mask_length`

Occurrences: 4

Context: ...ntiguous memory for in-place edit                 mask_length = attention_mask.shape[-1]                 paddin...

[View in documentation](modeling_umt5.py_docs.md)

### `mask_seq_length`

Occurrences: 2

Context: ...e calculated via length of past cache             mask_seq_length = past_key_values_length + seq_length            ...

[View in documentation](modeling_umt5.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...mask_length] = causal_mask[:, :, :, :mask_length].masked_fill(                     padding_mask, min_dtype     ...

[View in documentation](modeling_umt5.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...abels by `pad_token_id`         shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)         ...

[View in documentation](modeling_umt5.py_docs.md)

### `math`

Occurrences: 2

Context: ...se. """PyTorch UMT5 model."""  import copy import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_umt5.py_docs.md)

### `max_distance`

Occurrences: 6

Context: ...ative_positions. All relative         positions >=max_distance map to the same bucket. All relative positions <=...

[View in documentation](modeling_umt5.py_docs.md)

### `max_dtype`

Occurrences: 9

Context: ...hidden_states.dtype == torch.float16:             max_dtype = torch.finfo(hidden_states.dtype).max           ...

[View in documentation](modeling_umt5.py_docs.md)

### `max_exact`

Occurrences: 6

Context: ...ets are for exact increments in positions         max_exact = num_buckets // 2         is_small = relative_po...

[View in documentation](modeling_umt5.py_docs.md)

### `memory_position`

Occurrences: 3

Context: ...tion. The relative position is defined as         memory_position - query_position, i.e. the distance in tokens fro...

[View in documentation](modeling_umt5.py_docs.md)

### `mesh_tensorflow`

Occurrences: 6

Context: ...esh/blob/0cb87fe07da627bf0b7e60475d59f95ed6b5be3d/mesh_tensorflow/transformer/transformer_layers.py#L593          T...

[View in documentation](modeling_umt5.py_docs.md)

### `min_dtype`

Occurrences: 5

Context: ...hub.com/pytorch/pytorch/issues/110213             min_dtype = torch.finfo(dtype).min             causal_mask ...

[View in documentation](modeling_umt5.py_docs.md)

### `model_dim`

Occurrences: 3

Context: ...g):         super().__init__(config)         self.model_dim = config.d_model          self.shared = nn.Embedd...

[View in documentation](modeling_umt5.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...tates = outputs.last_hidden_state     ```"""      model_type = "umt5"     config: UMT5Config     _tied_weights...

[View in documentation](modeling_umt5.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import AttentionMaskConverter from ...modeling_la...

[View in documentation](modeling_umt5.py_docs.md)

### `modeling_bart`

Occurrences: 2

Context: ...             )          # Copied from models.bart.modeling_bart.BartModel.forward different to other models, T5 a...

[View in documentation](modeling_umt5.py_docs.md)

### `modeling_gptj`

Occurrences: 2

Context: ...    )      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_cau...

[View in documentation](modeling_umt5.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ..._mask_utils import AttentionMaskConverter from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_umt5.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_umt5.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import (    ...

[View in documentation](modeling_umt5.py_docs.md)

### `models.bart.modeling_bart.BartModel.forward`

Occurrences: 2

Context: ..._.__name__}"             )          # Copied from models.bart.modeling_bart.BartModel.forward different to other models, T5 automatically creat...

[View in documentation](modeling_umt5.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_umt5.py_docs.md)

### `n_heads`

Occurrences: 11

Context: ...elf.key_value_proj_dim = config.d_kv         self.n_heads = config.num_heads         self.dropout = config....

[View in documentation](modeling_umt5.py_docs.md)

### `new_embeddings`

Occurrences: 17

Context: ...f.post_init()      def set_input_embeddings(self, new_embeddings):         self.embed_tokens = new_embeddings     ...

[View in documentation](modeling_umt5.py_docs.md)

### `new_projection`

Occurrences: 2

Context: ...T, H * D) -> (B, T, H, D) -> (B, H, T, D)         new_projection = projection.view(new_projection_shape).permute(0...

[View in documentation](modeling_umt5.py_docs.md)

### `new_projection_shape`

Occurrences: 2

Context: ...rojection: torch.Tensor) -> torch.Tensor:         new_projection_shape = projection.size()[:-1] + (self.n_heads, self.ke...

[View in documentation](modeling_umt5.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...         )          shifted_input_ids = input_ids.new_zeros(input_ids.shape)         shifted_input_ids[..., 1...

[View in documentation](modeling_umt5.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...        }         return dummy_inputs      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_umt5.py_docs.md)

### `noisy_text`

Occurrences: 1

Context: ...izer.from_pretrained("google/umt5-small")     >>> noisy_text = "UN Offizier sagt, dass weiter <extra_id_0> wer...

[View in documentation](modeling_umt5.py_docs.md)

### `normed_hidden_states`

Occurrences: 4

Context: ...None,         cache_position=None,     ):         normed_hidden_states = self.layer_norm(hidden_states)         attentio...

[View in documentation](modeling_umt5.py_docs.md)

### `num_buckets`

Occurrences: 8

Context: ...hether the attention is bidirectional             num_buckets: an integer             max_distance: an integer ...

[View in documentation](modeling_umt5.py_docs.md)

### `num_decoder_layers`

Occurrences: 3

Context: ... False         decoder_config.num_layers = config.num_decoder_layers         self.decoder = UMT5Stack(decoder_config) ...

[View in documentation](modeling_umt5.py_docs.md)

### `num_heads`

Occurrences: 5

Context: ...j_dim = config.d_kv         self.n_heads = config.num_heads         self.dropout = config.dropout_rate       ...

[View in documentation](modeling_umt5.py_docs.md)

### `num_labels`

Occurrences: 15

Context: ... self.out_proj = nn.Linear(config.d_model, config.num_labels)      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_umt5.py_docs.md)

### `num_layers`

Occurrences: 4

Context: ...5Block(config, layer_idx=i) for i in range(config.num_layers)])         self.final_layer_norm = UMT5LayerNorm(...

[View in documentation](modeling_umt5.py_docs.md)

### `out_proj`

Occurrences: 6

Context: ...Dropout(p=config.classifier_dropout)         self.out_proj = nn.Linear(config.d_model, config.num_labels)   ...

[View in documentation](modeling_umt5.py_docs.md)

### `output_attentions`

Occurrences: 40

Context: ...key_values=None,         use_cache=False,         output_attentions=False,         cache_position=None,     ):       ...

[View in documentation](modeling_umt5.py_docs.md)

### `output_hidden_states`

Occurrences: 32

Context: ...che=None,         output_attentions=None,         output_hidden_states=None,         return_dict=None,         cache_pos...

[View in documentation](modeling_umt5.py_docs.md)

### `pad_token_id`

Occurrences: 11

Context: ...n_id = self.config.decoder_start_token_id         pad_token_id = self.config.pad_token_id          if decoder_st...

[View in documentation](modeling_umt5.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...length = attention_mask.shape[-1]                 padding_mask = causal_mask[:, :, :, :mask_length] + attention_...

[View in documentation](modeling_umt5.py_docs.md)

### `past_key_values`

Occurrences: 69

Context: ...en_states: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_umt5.py_docs.md)

### `past_key_values_length`

Occurrences: 5

Context: ...place             past_key_values = None          past_key_values_length = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_umt5.py_docs.md)

### `past_seen_tokens`

Occurrences: 3

Context: ...il         # to infer the attention mask.         past_seen_tokens = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_umt5.py_docs.md)

### `position_bias`

Occurrences: 7

Context: ...not self.has_relative_attention_bias:             position_bias = torch.zeros(                 (1, self.n_heads, ...

[View in documentation](modeling_umt5.py_docs.md)

### `position_bias_masked`

Occurrences: 2

Context: ...ition_bias = position_bias + causal_mask          position_bias_masked = position_bias         scores += position_bias_m...

[View in documentation](modeling_umt5.py_docs.md)

### `post_init`

Occurrences: 7

Context: ... self.gradient_checkpointing = False         self.post_init()      def set_input_embeddings(self, new_embeddi...

[View in documentation](modeling_umt5.py_docs.md)

### `prepare_decoder_input_ids_from_labels`

Occurrences: 2

Context: ....models.t5.modeling_t5.T5ForConditionalGeneration.prepare_decoder_input_ids_from_labels     def prepare_decoder_input_ids_from_labels(sel...

[View in documentation](modeling_umt5.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...bels.to(logits.device)             if self.config.problem_type is None:                 if self.config.num_label...

[View in documentation](modeling_umt5.py_docs.md)

### `qa_outputs`

Occurrences: 5

Context: ...std=factor * 1.0)             if hasattr(module, "qa_outputs"):                 init.normal_(module.qa_outputs...

[View in documentation](modeling_umt5.py_docs.md)

### `query_length`

Occurrences: 7

Context: ...turn relative_buckets      def compute_bias(self, query_length, key_length, device=None, cache_position=None):  ...

[View in documentation](modeling_umt5.py_docs.md)

### `query_position`

Occurrences: 1

Context: ... position is defined as         memory_position - query_position, i.e. the distance in tokens from the attending p...

[View in documentation](modeling_umt5.py_docs.md)

### `query_states`

Occurrences: 5

Context: ...tion = encoder_hidden_states is not None          query_states = self.q(hidden_states)         query_states = qu...

[View in documentation](modeling_umt5.py_docs.md)

### `real_seq_length`

Occurrences: 2

Context: ...he real length of queries (aka with past)         real_seq_length = seq_length + past_key_values.get_seq_length() i...

[View in documentation](modeling_umt5.py_docs.md)

### `relative_attention_bias`

Occurrences: 7

Context: ...tion(nn.Module):     """     T5's attention using relative_attention_bias.     """      def __init__(self, config, has_rela...

[View in documentation](modeling_umt5.py_docs.md)

### `relative_attention_max_distance`

Occurrences: 3

Context: ...onfig.relative_attention_num_buckets         self.relative_attention_max_distance = config.relative_attention_max_distance         ...

[View in documentation](modeling_umt5.py_docs.md)

### `relative_attention_num_buckets`

Occurrences: 4

Context: ...n_bias = has_relative_attention_bias         self.relative_attention_num_buckets = config.relative_attention_num_buckets         s...

[View in documentation](modeling_umt5.py_docs.md)

### `relative_buckets`

Occurrences: 4

Context: ...in the range [0, num_buckets)         """         relative_buckets = 0         num_buckets = self.relative_attention...

[View in documentation](modeling_umt5.py_docs.md)

### `relative_position`

Occurrences: 16

Context: ...ojection      def _relative_position_bucket(self, relative_position):         """         Adapted from Mesh Tensorflo...

[View in documentation](modeling_umt5.py_docs.md)

### `relative_position_bucket`

Occurrences: 2

Context: ...ition  # shape (query_length, key_length)         relative_position_bucket = self._relative_position_bucket(relative_positio...

[View in documentation](modeling_umt5.py_docs.md)

### `relative_position_if_large`

Occurrences: 5

Context: ...o = log_ratio * (num_buckets - max_exact)         relative_position_if_large = max_exact + log_ratio.to(torch.long)         re...

[View in documentation](modeling_umt5.py_docs.md)

### `relative_positions`

Occurrences: 1

Context: ...e_position and larger buckets for larger absolute relative_positions. All relative         positions >=max_distance ma...

[View in documentation](modeling_umt5.py_docs.md)

### `return_dict`

Occurrences: 58

Context: ...=None,         output_hidden_states=None,         return_dict=None,         cache_position=None,     ):        ...

[View in documentation](modeling_umt5.py_docs.md)

### `return_tensors`

Occurrences: 10

Context: ...0> verhandelt"     >>> inputs = tokenizer(inputs, return_tensors="pt")     >>> labels = tokenizer(label=label, ret...

[View in documentation](modeling_umt5.py_docs.md)

### `scaled_dot_product_attention`

Occurrences: 1

Context: ...      # using left padding. This is required by F.scaled_dot_product_attention memory-efficient attention path.             # De...

[View in documentation](modeling_umt5.py_docs.md)

### `self_attention_cache`

Occurrences: 2

Context: ...           curr_past_key_values = past_key_values.self_attention_cache         else:             curr_past_key_values = ...

[View in documentation](modeling_umt5.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...ache_position=None,     ):         hidden_states, self_attn_weights = self.layer[0](             hidden_states,      ...

[View in documentation](modeling_umt5.py_docs.md)

### `sentence_representation`

Occurrences: 2

Context: ...e, _, hidden_size = sequence_output.shape         sentence_representation = sequence_output[eos_mask, :].view(batch_size, -...

[View in documentation](modeling_umt5.py_docs.md)

### `seq_length`

Occurrences: 12

Context: ...[torch.Tensor] = None,     ):         batch_size, seq_length = hidden_states.shape[:2]          # if encoder_h...

[View in documentation](modeling_umt5.py_docs.md)

### `sequence_length`

Occurrences: 15

Context: ... None          dtype = input_tensor.dtype         sequence_length = input_tensor.shape[1]         if using_compilab...

[View in documentation](modeling_umt5.py_docs.md)

### `sequence_output`

Occurrences: 10

Context: ...cache_position=cache_position,         )          sequence_output = decoder_outputs[0]          if self.config.tie_...

[View in documentation](modeling_umt5.py_docs.md)

### `set_input_embeddings`

Occurrences: 16

Context: ...ointing = False         self.post_init()      def set_input_embeddings(self, new_embeddings):         self.embed_tokens ...

[View in documentation](modeling_umt5.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ...ocs for more information."             )          shifted_input_ids = input_ids.new_zeros(input_ids.shape)         sh...

[View in documentation](modeling_umt5.py_docs.md)

### `shifting`

Occurrences: 1

Context: ...ds is None:             # get decoder inputs from shifting lm labels to the right             decoder_input_...

[View in documentation](modeling_umt5.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_umt5.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...put_ids)         >>> tokenizer.decode(outputs[0], skip_special_tokens=True)         ```"""         use_cache = use_cach...

[View in documentation](modeling_umt5.py_docs.md)

### `start_logits`

Occurrences: 9

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_umt5.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_umt5.py_docs.md)

### `start_positions`

Occurrences: 9

Context: ...ional[tuple[tuple[torch.Tensor]]] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_umt5.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...5Config     base_model_prefix = "transformer"     supports_gradient_checkpointing = True      _can_compile_fullgraph = True     _no...

[View in documentation](modeling_umt5.py_docs.md)

### `target_length`

Occurrences: 8

Context: ...1]         if using_compilable_cache:             target_length = past_key_values.get_max_cache_shape()         e...

[View in documentation](modeling_umt5.py_docs.md)

### `target_sequence_length`

Occurrences: 8

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):             Indices of decoder in...

[View in documentation](modeling_umt5.py_docs.md)

### `text_target`

Occurrences: 1

Context: ...g in Syrien."     >>> inputs = tokenizer(article, text_target=summary, return_tensors="pt")      >>> outputs = ...

[View in documentation](modeling_umt5.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 6

Context: ...r_config.use_cache = False         encoder_config.tie_encoder_decoder = False         self.encoder = UMT5Stack(encoder_...

[View in documentation](modeling_umt5.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...if hasattr(module, "lm_head") and not self.config.tie_word_embeddings:                 init.normal_(module.lm_head.weig...

[View in documentation](modeling_umt5.py_docs.md)

### `torch`

Occurrences: 146

Context: ...t math from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_umt5.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_umt5.py_docs.md)

### `torch.nn.attention.flex_attention`

Occurrences: 1

Context: ...fig   if is_torch_flex_attn_available():     from torch.nn.attention.flex_attention import BlockMask      from ...integrations.flex_a...

[View in documentation](modeling_umt5.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_umt5.py_docs.md)

### `transformer_layers`

Occurrences: 2

Context: ...e60475d59f95ed6b5be3d/mesh_tensorflow/transformer/transformer_layers.py#L593          Translate relative position to a...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers`

Occurrences: 31

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.t5.modeling_t5.T5LayerNorm with T5->UMT5 c...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position`

Occurrences: 1

Context: ... causal_mask      @staticmethod     # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._prepare_4d_causal_attention_mask_with_cache_position     def _prepare_4d_causal_attention_mask_with_ca...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask`

Occurrences: 1

Context: ...ll_cross_attentions,         )      # Copied from transformers.models.gptj.modeling_gptj.GPTJModel._update_causal_mask     def _update_causal_mask(         self,       ...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ClassificationHead`

Occurrences: 1

Context: ..._weights)          return outputs   # Copied from transformers.models.t5.modeling_t5.T5ClassificationHead with T5->UMT5 class UMT5ClassificationHead(nn.Mod...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5DenseActDense`

Occurrences: 1

Context: ...eturn self.weight * hidden_states   # Copied from transformers.models.t5.modeling_t5.T5DenseActDense with T5->UMT5 class UMT5DenseActDense(nn.Module):...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5DenseGatedActDense`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.t5.modeling_t5.T5DenseGatedActDense with T5->UMT5 class UMT5DenseGatedActDense(nn.Mod...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5EncoderModel.forward`

Occurrences: 1

Context: ...lf.encoder      @auto_docstring     # Copied from transformers.models.t5.modeling_t5.T5EncoderModel.forward with T5->UMT5, google-t5/t5-small->google/umt5-sm...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5EncoderModel.get_encoder`

Occurrences: 1

Context: ...put_embeddings(new_embeddings)      # Copied from transformers.models.t5.modeling_t5.T5EncoderModel.get_encoder     def get_encoder(self):         return self.en...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5EncoderModel.get_input_embeddings`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.t5.modeling_t5.T5EncoderModel.get_input_embeddings     def get_input_embeddings(self):         retur...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5EncoderModel.set_input_embeddings`

Occurrences: 1

Context: ...f):         return self.shared      # Copied from transformers.models.t5.modeling_t5.T5EncoderModel.set_input_embeddings     def set_input_embeddings(self, new_embeddings...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ForConditionalGeneration.get_encoder`

Occurrences: 1

Context: ...put_embeddings(new_embeddings)      # Copied from transformers.models.t5.modeling_t5.T5ForConditionalGeneration.get_encoder     def get_encoder(self):         return self.en...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ForConditionalGeneration.get_input_embeddings`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.t5.modeling_t5.T5ForConditionalGeneration.get_input_embeddings     def get_input_embeddings(self):         retur...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ForConditionalGeneration.prepare_decoder_input_ids_from_labels`

Occurrences: 1

Context: ..._outputs.attentions,         )      # Copied from transformers.models.t5.modeling_t5.T5ForConditionalGeneration.prepare_decoder_input_ids_from_labels     def prepare_decoder_input_ids_from_labels(sel...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ForConditionalGeneration.set_input_embeddings`

Occurrences: 1

Context: ...f):         return self.shared      # Copied from transformers.models.t5.modeling_t5.T5ForConditionalGeneration.set_input_embeddings     def set_input_embeddings(self, new_embeddings...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ForQuestionAnswering.get_encoder`

Occurrences: 1

Context: ...put_embeddings(new_embeddings)      # Copied from transformers.models.t5.modeling_t5.T5ForQuestionAnswering.get_encoder     def get_encoder(self):         return self.en...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ForQuestionAnswering.get_input_embeddings`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.t5.modeling_t5.T5ForQuestionAnswering.get_input_embeddings     def get_input_embeddings(self):         retur...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ForQuestionAnswering.set_input_embeddings`

Occurrences: 1

Context: ...f):         return self.shared      # Copied from transformers.models.t5.modeling_t5.T5ForQuestionAnswering.set_input_embeddings     def set_input_embeddings(self, new_embeddings...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ForSequenceClassification.__init__`

Occurrences: 1

Context: ...lative_attention_bias.weight"]      # Copied from transformers.models.t5.modeling_t5.T5ForSequenceClassification.__init__ with T5->UMT5     def __init__(self, config: UMT5...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ForTokenClassification.__init__`

Occurrences: 1

Context: ...lative_attention_bias.weight"]      # Copied from transformers.models.t5.modeling_t5.T5ForTokenClassification.__init__ with T5->UMT5     def __init__(self, config: UMT5...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ForTokenClassification.forward`

Occurrences: 1

Context: ...ost_init()      @auto_docstring     # Copied from transformers.models.t5.modeling_t5.T5ForTokenClassification.forward with T5->UMT5, t5->umt5     def forward(         ...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5LayerFF`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.t5.modeling_t5.T5LayerFF with T5->UMT5 class UMT5LayerFF(nn.Module):     d...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5LayerNorm`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.t5.modeling_t5.T5LayerNorm with T5->UMT5 class UMT5LayerNorm(nn.Module):    ...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5Model.get_encoder`

Occurrences: 1

Context: ...put_embeddings(new_embeddings)      # Copied from transformers.models.t5.modeling_t5.T5Model.get_encoder     def get_encoder(self):         return self.en...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5Model.get_input_embeddings`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.t5.modeling_t5.T5Model.get_input_embeddings     def get_input_embeddings(self):         retur...

[View in documentation](modeling_umt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5Model.set_input_embeddings`

Occurrences: 1

Context: ...f):         return self.shared      # Copied from transformers.models.t5.modeling_t5.T5Model.set_input_embeddings     def set_input_embeddings(self, new_embeddings...

[View in documentation](modeling_umt5.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...s = nn.functional.softmax(scores.float(), dim=-1).type_as(scores)         attn_weights = nn.functional.drop...

[View in documentation](modeling_umt5.py_docs.md)

### `typing`

Occurrences: 1

Context: ...orch UMT5 model."""  import copy import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_umt5.py_docs.md)

### `unique_consecutive`

Occurrences: 1

Context: ....to(sequence_output.device)          if len(torch.unique_consecutive(eos_mask.sum(1))) > 1:             raise ValueErr...

[View in documentation](modeling_umt5.py_docs.md)

### `use_cache`

Occurrences: 49

Context: ..._mask=None,         past_key_values=None,         use_cache=False,         output_attentions=False,         c...

[View in documentation](modeling_umt5.py_docs.md)

### `use_return_dict`

Occurrences: 8

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_umt5.py_docs.md)

### `using_compilable_cache`

Occurrences: 3

Context: ...h() if past_key_values is not None else 0         using_compilable_cache = past_key_values.is_compileable if past_key_valu...

[View in documentation](modeling_umt5.py_docs.md)

### `value_states`

Occurrences: 9

Context: ... generated id, we can subsequently re-use all key/value_states from cache                 curr_past_key_values =...

[View in documentation](modeling_umt5.py_docs.md)

### `variance_epsilon`

Occurrences: 2

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_umt5.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...)         self.embed_tokens = nn.Embedding(config.vocab_size, config.d_model)         self.is_decoder = config...

[View in documentation](modeling_umt5.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...x is None and self.is_decoder:             logger.warning_once(                 f"Instantiating a decoder {self....

[View in documentation](modeling_umt5.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...ve_position = -torch.min(relative_position, torch.zeros_like(relative_position))         # now relative_positi...

[View in documentation](modeling_umt5.py_docs.md)

