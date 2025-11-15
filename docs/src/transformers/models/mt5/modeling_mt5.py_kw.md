# Keywords: modeling_mt5.py

**File**: `src/transformers/models/mt5/modeling_mt5.py`
**Keywords extracted**: 286

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_mt5.py_docs.md)

### `AutoTokenizer`

Occurrences: 22

Context: ...python     >>> from transformers import MT5Model, AutoTokenizer      >>> model = MT5Model.from_pretrained("google...

[View in documentation](modeling_mt5.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_mt5.py_docs.md)

### `BartModel`

Occurrences: 2

Context: ...          # Copied from models.bart.modeling_bart.BartModel.forward different to other models, MT5 automatica...

[View in documentation](modeling_mt5.py_docs.md)

### `BaseModelOutput`

Occurrences: 8

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modeling_mt5.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 2

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,     Seq2SeqLMOutput,     Seq2SeqModelOutput,    ...

[View in documentation](modeling_mt5.py_docs.md)

### `BoolTensor`

Occurrences: 7

Context: ...e,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         encoder_outputs: Optional[tuple[...

[View in documentation](modeling_mt5.py_docs.md)

### `Cache`

Occurrences: 3

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_mt5.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 5

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_mt5.py_docs.md)

### `DenseReluDense`

Occurrences: 3

Context: ...         if config.is_gated_act:             self.DenseReluDense = MT5DenseGatedActDense(config)         else:    ...

[View in documentation](modeling_mt5.py_docs.md)

### `DynamicCache`

Occurrences: 5

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_mt5.py_docs.md)

### `EncDecAttention`

Occurrences: 6

Context: ... = None):         super().__init__()         self.EncDecAttention = MT5Attention(config, has_relative_attention_bia...

[View in documentation](modeling_mt5.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 5

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_mt5.py_docs.md)

### `FloatTensor`

Occurrences: 17

Context: ...r] = None,         attention_mask: Optional[torch.FloatTensor] = None,         decoder_input_ids: Optional[torc...

[View in documentation](modeling_mt5.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...masking_utils import create_bidirectional...

[View in documentation](modeling_mt5.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_mt5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ight 2020 Mesh TensorFlow authors, T5 Authors and HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_mt5.py_docs.md)

### `LongTensor`

Occurrences: 29

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.F...

[View in documentation](modeling_mt5.py_docs.md)

### `MT5Attention`

Occurrences: 4

Context: ...els.t5.modeling_t5.T5Attention with T5->MT5 class MT5Attention(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_mt5.py_docs.md)

### `MT5Block`

Occurrences: 3

Context: ....models.t5.modeling_t5.T5Block with T5->MT5 class MT5Block(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_mt5.py_docs.md)

### `MT5ClassificationHead`

Occurrences: 3

Context: ...deling_t5.T5ClassificationHead with T5->MT5 class MT5ClassificationHead(nn.Module):     """Head for sentence-level classi...

[View in documentation](modeling_mt5.py_docs.md)

### `MT5Config`

Occurrences: 16

Context: ...ng,     logging, ) from .configuration_mt5 import MT5Config   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_mt5.py_docs.md)

### `MT5DenseActDense`

Occurrences: 3

Context: ...t5.modeling_t5.T5DenseActDense with T5->MT5 class MT5DenseActDense(nn.Module):     def __init__(self, config: MT5Con...

[View in documentation](modeling_mt5.py_docs.md)

### `MT5DenseGatedActDense`

Occurrences: 3

Context: ...deling_t5.T5DenseGatedActDense with T5->MT5 class MT5DenseGatedActDense(nn.Module):     def __init__(self, config: MT5Con...

[View in documentation](modeling_mt5.py_docs.md)

### `MT5EncoderModel`

Occurrences: 8

Context: ...          (MT5Model, MT5ForConditionalGeneration, MT5EncoderModel, MT5ForQuestionAnswering),         ):            ...

[View in documentation](modeling_mt5.py_docs.md)

### `MT5ForConditionalGeneration`

Occurrences: 8

Context: ...tance(             module,             (MT5Model, MT5ForConditionalGeneration, MT5EncoderModel, MT5ForQuestionAnswering),      ...

[View in documentation](modeling_mt5.py_docs.md)

### `MT5ForQuestionAnswering`

Occurrences: 3

Context: ...el, MT5ForConditionalGeneration, MT5EncoderModel, MT5ForQuestionAnswering),         ):             init.normal_(module.shar...

[View in documentation](modeling_mt5.py_docs.md)

### `MT5ForSequenceClassification`

Occurrences: 2

Context: ... output) e.g. for GLUE     tasks.     """ ) class MT5ForSequenceClassification(MT5PreTrainedModel):     _keys_to_ignore_on_load_...

[View in documentation](modeling_mt5.py_docs.md)

### `MT5ForTokenClassification`

Occurrences: 3

Context: ....qa_outputs.bias)         elif isinstance(module, MT5ForTokenClassification):             if hasattr(module, "classifier"):  ...

[View in documentation](modeling_mt5.py_docs.md)

### `MT5LayerCrossAttention`

Occurrences: 2

Context: ...eling_t5.T5LayerCrossAttention with T5->MT5 class MT5LayerCrossAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_mt5.py_docs.md)

### `MT5LayerFF`

Occurrences: 2

Context: ...odels.t5.modeling_t5.T5LayerFF with T5->MT5 class MT5LayerFF(nn.Module):     def __init__(self, config: MT5Con...

[View in documentation](modeling_mt5.py_docs.md)

### `MT5LayerNorm`

Occurrences: 6

Context: ...els.t5.modeling_t5.T5LayerNorm with T5->MT5 class MT5LayerNorm(nn.Module):     def __init__(self, hidden_size, e...

[View in documentation](modeling_mt5.py_docs.md)

### `MT5LayerSelfAttention`

Occurrences: 2

Context: ...deling_t5.T5LayerSelfAttention with T5->MT5 class MT5LayerSelfAttention(nn.Module):     def __init__(self, config, has_re...

[View in documentation](modeling_mt5.py_docs.md)

### `MT5Model`

Occurrences: 9

Context: ...elif isinstance(             module,             (MT5Model, MT5ForConditionalGeneration, MT5EncoderModel, MT...

[View in documentation](modeling_mt5.py_docs.md)

### `MT5PreTrainedModel`

Occurrences: 9

Context: ..._t5.T5PreTrainedModel with T5->MT5, t5->mt5 class MT5PreTrainedModel(PreTrainedModel):     config: MT5Config     base_...

[View in documentation](modeling_mt5.py_docs.md)

### `MT5Stack`

Occurrences: 8

Context: ....models.t5.modeling_t5.T5Stack with T5->MT5 class MT5Stack(MT5PreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_mt5.py_docs.md)

### `Mesh`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2020 Mesh TensorFlow authors, T5 Authors and HuggingFace In...

[View in documentation](modeling_mt5.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...coder = config.is_decoder         self.layer = nn.ModuleList()         self.layer.append(             MT5Layer...

[View in documentation](modeling_mt5.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ... and inputs_embeds is not None:             raise NotImplementedError(                 f"Passing input embeddings is cu...

[View in documentation](modeling_mt5.py_docs.md)

### `Optional`

Occurrences: 70

Context: ...l."""  import copy import math from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_mt5.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import (     DUMMY_INPUTS,     DUMM...

[View in documentation](modeling_mt5.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 20

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_mt5.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch mT5 model."""  import copy import math from typin...

[View in documentation](modeling_mt5.py_docs.md)

### `SelfAttention`

Occurrences: 2

Context: ... = None):         super().__init__()         self.SelfAttention = MT5Attention(             config, has_relative_...

[View in documentation](modeling_mt5.py_docs.md)

### `TensorFlow`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2020 Mesh TensorFlow authors, T5 Authors and HuggingFace Inc. team. # ...

[View in documentation](modeling_mt5.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...lOutput,     Seq2SeqSequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_mt5.py_docs.md)

### `ValueError`

Occurrences: 9

Context: ...decoder_start_token_id is None:             raise ValueError(                 "self.model.config.decoder_start...

[View in documentation](modeling_mt5.py_docs.md)

### `__init__`

Occurrences: 38

Context: ...th T5->MT5 class MT5LayerNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """        ...

[View in documentation](modeling_mt5.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...return dummy_inputs      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_mt5.py_docs.md)

### `_relative_position_bucket`

Occurrences: 2

Context: ..._checkpointing = False      @staticmethod     def _relative_position_bucket(relative_position, bidirectional=True, num_bucket...

[View in documentation](modeling_mt5.py_docs.md)

### `_shift_right`

Occurrences: 6

Context: ...n=0.0, std=factor * ((d_model) ** -0.5))      def _shift_right(self, input_ids):         decoder_start_token_id ...

[View in documentation](modeling_mt5.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None         all_c...

[View in documentation](modeling_mt5.py_docs.md)

### `all_cross_attentions`

Occurrences: 5

Context: ...tions = () if output_attentions else None         all_cross_attentions = () if (output_attentions and self.is_decoder) e...

[View in documentation](modeling_mt5.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...tes=encoder_hidden_states,             )          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_mt5.py_docs.md)

### `attention_mask`

Occurrences: 41

Context: ...ard(         self,         hidden_states,         attention_mask=None,         position_bias=None,         past_ke...

[View in documentation](modeling_mt5.py_docs.md)

### `attention_output`

Occurrences: 6

Context: ...n_states = self.layer_norm(hidden_states)         attention_output = self.SelfAttention(             normed_hidden_s...

[View in documentation](modeling_mt5.py_docs.md)

### `attention_outputs`

Occurrences: 4

Context: ...hidden_states = self_attention_outputs[0]         attention_outputs = self_attention_outputs[1:]  # Keep self-attenti...

[View in documentation](modeling_mt5.py_docs.md)

### `attn_output`

Occurrences: 8

Context: ... p=self.dropout, training=self.training)          attn_output = torch.matmul(attn_weights, value_states)       ...

[View in documentation](modeling_mt5.py_docs.md)

### `attn_weights`

Occurrences: 5

Context: ...ch_size, n_heads, seq_length, key_length)         attn_weights = nn.functional.softmax(scores.float(), dim=-1).t...

[View in documentation](modeling_mt5.py_docs.md)

### `auto_docstring`

Occurrences: 14

Context: ...ls import (     DUMMY_INPUTS,     DUMMY_MASK,     auto_docstring,     logging, ) from .configuration_mt5 import MT...

[View in documentation](modeling_mt5.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...Model(PreTrainedModel):     config: MT5Config     base_model_prefix = "transformer"     supports_gradient_checkpointi...

[View in documentation](modeling_mt5.py_docs.md)

### `batch_size`

Occurrences: 29

Context: ...ey_value_states).         """         # Input is (batch_size, seq_length, dim)         # Mask is (batch_size, ...

[View in documentation](modeling_mt5.py_docs.md)

### `cache`

Occurrences: 5

Context: ...can subsequently re-use all key/value_states from cache                 curr_past_key_values = past_key_v...

[View in documentation](modeling_mt5.py_docs.md)

### `cache_position`

Occurrences: 34

Context: ...bias(self, query_length, key_length, device=None, cache_position=None):         """Compute binned relative positio...

[View in documentation](modeling_mt5.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_mt5.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...             if mask is not None:                 causal_mask = mask[:, :, :, : key_states.shape[-2]]          ...

[View in documentation](modeling_mt5.py_docs.md)

### `clamp_value`

Occurrences: 9

Context: ...hidden_states.dtype == torch.float16:             clamp_value = torch.where(                 torch.isinf(hidden...

[View in documentation](modeling_mt5.py_docs.md)

### `classification_head`

Occurrences: 2

Context: ... self.transformer = MT5Model(config)         self.classification_head = MT5ClassificationHead(config)          # Initia...

[View in documentation](modeling_mt5.py_docs.md)

### `classifier_dropout`

Occurrences: 2

Context: ...model)         self.dropout = nn.Dropout(p=config.classifier_dropout)         self.out_proj = nn.Linear(config.d_model...

[View in documentation](modeling_mt5.py_docs.md)

### `compute_bias`

Occurrences: 2

Context: ...f_large)         return relative_buckets      def compute_bias(self, query_length, key_length, device=None, cach...

[View in documentation](modeling_mt5.py_docs.md)

### `context_position`

Occurrences: 3

Context: ...ce         if cache_position is None:             context_position = torch.arange(query_length, dtype=torch.long, de...

[View in documentation](modeling_mt5.py_docs.md)

### `copy`

Occurrences: 8

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](modeling_mt5.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 3

Context: ...port GenerationMixin from ...masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_layers impor...

[View in documentation](modeling_mt5.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: .....masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_mt5.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_mt5.py_docs.md)

### `cross_attention_outputs`

Occurrences: 3

Context: ...t None         if do_cross_attention:             cross_attention_outputs = self.layer[1](                 hidden_states,  ...

[View in documentation](modeling_mt5.py_docs.md)

### `cross_attentions`

Occurrences: 10

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_states = curr_past_key_values.lay...

[View in documentation](modeling_mt5.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...e all key/value_states from cache                 curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_mt5.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_mt5.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     MT5 Model with a `language modeling` head...

[View in documentation](modeling_mt5.py_docs.md)

### `d_ff`

Occurrences: 7

Context: ...       self.wi = nn.Linear(config.d_model, config.d_ff, bias=False)         self.wo = nn.Linear(config.d...

[View in documentation](modeling_mt5.py_docs.md)

### `d_kv`

Occurrences: 2

Context: ....d_model         self.key_value_proj_dim = config.d_kv         self.n_heads = config.num_heads         s...

[View in documentation](modeling_mt5.py_docs.md)

### `d_model`

Occurrences: 38

Context: ...r().__init__()         self.wi = nn.Linear(config.d_model, config.d_ff, bias=False)         self.wo = nn.Li...

[View in documentation](modeling_mt5.py_docs.md)

### `decoder_attention_mask`

Occurrences: 14

Context: ...             "input_ids": input_ids,             "decoder_attention_mask": input_mask,         }         return dummy_inpu...

[View in documentation](modeling_mt5.py_docs.md)

### `decoder_attentions`

Occurrences: 5

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_mt5.py_docs.md)

### `decoder_config`

Occurrences: 15

Context: ... self.encoder = MT5Stack(encoder_config)          decoder_config = copy.deepcopy(config)         decoder_config.is...

[View in documentation](modeling_mt5.py_docs.md)

### `decoder_hidden_states`

Occurrences: 5

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modeling_mt5.py_docs.md)

### `decoder_input_ids`

Occurrences: 51

Context: ...DUMMY_MASK)         dummy_inputs = {             "decoder_input_ids": input_ids,             "input_ids": input_ids, ...

[View in documentation](modeling_mt5.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 16

Context: ...ts_embeds: Optional[torch.Tensor] = None,         decoder_inputs_embeds: Optional[torch.Tensor] = None,         use_cache...

[View in documentation](modeling_mt5.py_docs.md)

### `decoder_outputs`

Occurrences: 21

Context: ...es = encoder_outputs[0]          # Decode         decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modeling_mt5.py_docs.md)

### `decoder_start_token_id`

Occurrences: 5

Context: ...)      def _shift_right(self, input_ids):         decoder_start_token_id = self.config.decoder_start_token_id         pad_...

[View in documentation](modeling_mt5.py_docs.md)

### `dense_act_fn`

Occurrences: 2

Context: ...ig.dropout_rate)         self.act = ACT2FN[config.dense_act_fn]      def forward(self, hidden_states):         h...

[View in documentation](modeling_mt5.py_docs.md)

### `do_cross_attention`

Occurrences: 2

Context: ...ates, min=-clamp_value, max=clamp_value)          do_cross_attention = self.is_decoder and encoder_hidden_states is no...

[View in documentation](modeling_mt5.py_docs.md)

### `dropout_rate`

Occurrences: 7

Context: ...s=False)         self.dropout = nn.Dropout(config.dropout_rate)         self.act = ACT2FN[config.dense_act_fn]  ...

[View in documentation](modeling_mt5.py_docs.md)

### `dummy_inputs`

Occurrences: 3

Context: ...p_in_fp32_modules = ["wo"]      @property     def dummy_inputs(self):         input_ids = torch.tensor(DUMMY_INP...

[View in documentation](modeling_mt5.py_docs.md)

### `embed_tokens`

Occurrences: 11

Context: ...):         super().__init__(config)          self.embed_tokens = nn.Embedding(config.vocab_size, config.d_model)...

[View in documentation](modeling_mt5.py_docs.md)

### `encoder_attention_mask`

Occurrences: 7

Context: ...None,         encoder_hidden_states=None,         encoder_attention_mask=None,         encoder_decoder_position_bias=None,...

[View in documentation](modeling_mt5.py_docs.md)

### `encoder_attentions`

Occurrences: 5

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )   @auto_doc...

[View in documentation](modeling_mt5.py_docs.md)

### `encoder_config`

Occurrences: 19

Context: ...dding(config.vocab_size, config.d_model)          encoder_config = copy.deepcopy(config)         encoder_config.is...

[View in documentation](modeling_mt5.py_docs.md)

### `encoder_decoder_position_bias`

Occurrences: 5

Context: ...one,         encoder_attention_mask=None,         encoder_decoder_position_bias=None,         past_key_values=None,         use_c...

[View in documentation](modeling_mt5.py_docs.md)

### `encoder_extended_attention_mask`

Occurrences: 3

Context: ...ntion_mask=attention_mask,             )          encoder_extended_attention_mask = None         if self.is_decoder and encoder_hid...

[View in documentation](modeling_mt5.py_docs.md)

### `encoder_hidden_states`

Occurrences: 17

Context: ...on_mask=None,         position_bias=None,         encoder_hidden_states=None,         encoder_attention_mask=None,       ...

[View in documentation](modeling_mt5.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 5

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_mt5.py_docs.md)

### `encoder_outputs`

Occurrences: 50

Context: ..._mask: Optional[torch.BoolTensor] = None,         encoder_outputs: Optional[tuple[tuple[torch.FloatTensor]]] = None...

[View in documentation](modeling_mt5.py_docs.md)

### `end_logits`

Occurrences: 8

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_mt5.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_mt5.py_docs.md)

### `end_positions`

Occurrences: 9

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         input...

[View in documentation](modeling_mt5.py_docs.md)

### `eos_mask`

Occurrences: 3

Context: ...  )         sequence_output = outputs[0]          eos_mask = input_ids.eq(self.config.eos_token_id).to(seque...

[View in documentation](modeling_mt5.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...s[0]          eos_mask = input_ids.eq(self.config.eos_token_id).to(sequence_output.device)          if len(torch...

[View in documentation](modeling_mt5.py_docs.md)

### `err_msg_prefix`

Occurrences: 6

Context: ...t None and inputs_embeds is not None:             err_msg_prefix = "decoder_" if self.is_decoder else ""          ...

[View in documentation](modeling_mt5.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ... range(config.num_layers)]         )         self.final_layer_norm = MT5LayerNorm(config.d_model, eps=config.layer_n...

[View in documentation](modeling_mt5.py_docs.md)

### `forward`

Occurrences: 26

Context: ...ze))         self.variance_epsilon = eps      def forward(self, hidden_states):         # MT5 uses a layer_...

[View in documentation](modeling_mt5.py_docs.md)

### `forwarded_states`

Occurrences: 4

Context: ...e)      def forward(self, hidden_states):         forwarded_states = self.layer_norm(hidden_states)         forwarde...

[View in documentation](modeling_mt5.py_docs.md)

### `from_pretrained`

Occurrences: 12

Context: ...MT5Model, AutoTokenizer      >>> model = MT5Model.from_pretrained("google/mt5-small")     >>> tokenizer = AutoToken...

[View in documentation](modeling_mt5.py_docs.md)

### `full_like`

Occurrences: 1

Context: ...in(             relative_position_if_large, torch.full_like(relative_position_if_large, num_buckets - 1)     ...

[View in documentation](modeling_mt5.py_docs.md)

### `get_encoder`

Occurrences: 8

Context: ...d from transformers.models.t5.modeling_t5.T5Model.get_encoder     def get_encoder(self):         return self.en...

[View in documentation](modeling_mt5.py_docs.md)

### `get_input_embeddings`

Occurrences: 7

Context: ...d from transformers.models.t5.modeling_t5.T5Model.get_input_embeddings     def get_input_embeddings(self):         retur...

[View in documentation](modeling_mt5.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...iguration_mt5 import MT5Config   logger = logging.get_logger(__name__)   # Copied from transformers.models.t5....

[View in documentation](modeling_mt5.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modeling_mt5.py_docs.md)

### `gradient_checkpointing`

Occurrences: 4

Context: ...ttention_num_buckets, self.n_heads)          self.gradient_checkpointing = False      @staticmethod     def _relative_posi...

[View in documentation](modeling_mt5.py_docs.md)

### `has_relative_attention_bias`

Occurrences: 14

Context: ...         self,         config: MT5Config,         has_relative_attention_bias=False,         layer_idx: Optional[int] = None,  ...

[View in documentation](modeling_mt5.py_docs.md)

### `hidden_gelu`

Occurrences: 2

Context: ...n]      def forward(self, hidden_states):         hidden_gelu = self.act(self.wi_0(hidden_states))         hidd...

[View in documentation](modeling_mt5.py_docs.md)

### `hidden_linear`

Occurrences: 2

Context: ...gelu = self.act(self.wi_0(hidden_states))         hidden_linear = self.wi_1(hidden_states)         hidden_states ...

[View in documentation](modeling_mt5.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...s MT5LayerNorm(nn.Module):     def __init__(self, hidden_size, eps=1e-6):         """         Construct a layer...

[View in documentation](modeling_mt5.py_docs.md)

### `hidden_state`

Occurrences: 1

Context: ...ut_ids     >>> outputs = model(input_ids)     >>> hidden_state = outputs.last_hidden_state     ```"""      model...

[View in documentation](modeling_mt5.py_docs.md)

### `hidden_states`

Occurrences: 121

Context: ...elf.variance_epsilon = eps      def forward(self, hidden_states):         # MT5 uses a layer_norm which only scal...

[View in documentation](modeling_mt5.py_docs.md)

### `ignore_index`

Occurrences: 2

Context: ...not None:             loss_fct = CrossEntropyLoss(ignore_index=-100)             # move labels to correct device...

[View in documentation](modeling_mt5.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_mt5.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_mt5.py_docs.md)

### `initializer_factor`

Occurrences: 1

Context: ...alize the weights"""         factor = self.config.initializer_factor  # Used for testing weights initialization       ...

[View in documentation](modeling_mt5.py_docs.md)

### `inner_dim`

Occurrences: 6

Context: ...  self.dropout = config.dropout_rate         self.inner_dim = self.n_heads * self.key_value_proj_dim         ...

[View in documentation](modeling_mt5.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...              config=self.config,                 input_embeds=inputs_embeds,                 attention_mask=att...

[View in documentation](modeling_mt5.py_docs.md)

### `input_ids`

Occurrences: 83

Context: ...    @property     def dummy_inputs(self):         input_ids = torch.tensor(DUMMY_INPUTS)         input_mask =...

[View in documentation](modeling_mt5.py_docs.md)

### `input_mask`

Occurrences: 2

Context: ...   input_ids = torch.tensor(DUMMY_INPUTS)         input_mask = torch.tensor(DUMMY_MASK)         dummy_inputs =...

[View in documentation](modeling_mt5.py_docs.md)

### `input_shape`

Occurrences: 4

Context: ...)         elif input_ids is not None:             input_shape = input_ids.size()             input_ids = input_...

[View in documentation](modeling_mt5.py_docs.md)

### `inputs_embeds`

Occurrences: 35

Context: ...one,         encoder_attention_mask=None,         inputs_embeds=None,         past_key_values=None,         use_c...

[View in documentation](modeling_mt5.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ...s a cross-attention layer for the decoder         is_cross_attention = key_value_states is not None          query_sta...

[View in documentation](modeling_mt5.py_docs.md)

### `is_decoder`

Occurrences: 26

Context: ...e,     ):         super().__init__()         self.is_decoder = config.is_decoder         self.has_relative_att...

[View in documentation](modeling_mt5.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ...ey_values is None:                 if self.config.is_encoder_decoder:                     past_key_values = EncoderDec...

[View in documentation](modeling_mt5.py_docs.md)

### `is_gated_act`

Occurrences: 1

Context: ...ig):         super().__init__()         if config.is_gated_act:             self.DenseReluDense = MT5DenseGatedA...

[View in documentation](modeling_mt5.py_docs.md)

### `is_small`

Occurrences: 2

Context: ...ions         max_exact = num_buckets // 2         is_small = relative_position < max_exact          # The ot...

[View in documentation](modeling_mt5.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ... used. Otherwise we'll get `DynamicCache`         is_updated = False         if isinstance(past_key_values, En...

[View in documentation](modeling_mt5.py_docs.md)

### `key_length`

Occurrences: 12

Context: ...buckets      def compute_bias(self, query_length, key_length, device=None, cache_position=None):         """Co...

[View in documentation](modeling_mt5.py_docs.md)

### `key_states`

Occurrences: 10

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_mt5.py_docs.md)

### `key_value_proj_dim`

Occurrences: 8

Context: ...       self.d_model = config.d_model         self.key_value_proj_dim = config.d_kv         self.n_heads = config.num_h...

[View in documentation](modeling_mt5.py_docs.md)

### `key_value_states`

Occurrences: 10

Context: ...        hidden_states,         mask=None,         key_value_states=None,         position_bias=None,         past_ke...

[View in documentation](modeling_mt5.py_docs.md)

### `last_hidden_state`

Occurrences: 13

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_mt5.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ... decoder_input_ids=decoder_input_ids)         >>> last_hidden_states = outputs.last_hidden_state         ```"""       ...

[View in documentation](modeling_mt5.py_docs.md)

### `layer_idx`

Occurrences: 23

Context: ...       has_relative_attention_bias=False,         layer_idx: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_mt5.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...states = self.dropout(inputs_embeds)          for layer_module in self.block:             if output_hidden_state...

[View in documentation](modeling_mt5.py_docs.md)

### `layer_norm`

Occurrences: 7

Context: ...orward(self, hidden_states):         # MT5 uses a layer_norm which only scales and doesn't shift, which is als...

[View in documentation](modeling_mt5.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 4

Context: ...er_norm = MT5LayerNorm(config.d_model, eps=config.layer_norm_epsilon)         self.dropout = nn.Dropout(config.dropout...

[View in documentation](modeling_mt5.py_docs.md)

### `layer_output`

Occurrences: 2

Context: ... cache_position=cache_position,         )         layer_output = hidden_states + self.dropout(attention_output[0...

[View in documentation](modeling_mt5.py_docs.md)

### `layer_outputs`

Occurrences: 7

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states,   ...

[View in documentation](modeling_mt5.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...std=factor * 1.0)             if hasattr(module, "lm_head") and not self.config.tie_word_embeddings:       ...

[View in documentation](modeling_mt5.py_docs.md)

### `lm_logits`

Occurrences: 6

Context: ...sequence_output * (self.model_dim**-0.5)          lm_logits = self.lm_head(sequence_output)          loss = N...

[View in documentation](modeling_mt5.py_docs.md)

### `loss_fct`

Occurrences: 14

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss(ignore_index=-100)            ...

[View in documentation](modeling_mt5.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...abels by `pad_token_id`         shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)         ...

[View in documentation](modeling_mt5.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_bidirectional_mask, create_causal_m...

[View in documentation](modeling_mt5.py_docs.md)

### `math`

Occurrences: 2

Context: ...nse. """PyTorch mT5 model."""  import copy import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_mt5.py_docs.md)

### `max_distance`

Occurrences: 7

Context: ...ive_position, bidirectional=True, num_buckets=32, max_distance=128):         """         Adapted from Mesh Tenso...

[View in documentation](modeling_mt5.py_docs.md)

### `max_exact`

Occurrences: 6

Context: ...ets are for exact increments in positions         max_exact = num_buckets // 2         is_small = relative_po...

[View in documentation](modeling_mt5.py_docs.md)

### `memory_position`

Occurrences: 3

Context: ...tion. The relative position is defined as         memory_position - query_position, i.e. the distance in tokens fro...

[View in documentation](modeling_mt5.py_docs.md)

### `mesh_tensorflow`

Occurrences: 1

Context: ...esh/blob/0cb87fe07da627bf0b7e60475d59f95ed6b5be3d/mesh_tensorflow/transformer/transformer_layers.py#L593          T...

[View in documentation](modeling_mt5.py_docs.md)

### `model_dim`

Occurrences: 3

Context: ...g):         super().__init__(config)         self.model_dim = config.d_model          self.shared = nn.Embedd...

[View in documentation](modeling_mt5.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...tates = outputs.last_hidden_state     ```"""      model_type = "mt5"     config: MT5Config     _keys_to_ignore...

[View in documentation](modeling_mt5.py_docs.md)

### `modeling_bart`

Occurrences: 2

Context: ...             )          # Copied from models.bart.modeling_bart.BartModel.forward different to other models, MT5 ...

[View in documentation](modeling_mt5.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...te_bidirectional_mask, create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_mt5.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_mt5.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import (    ...

[View in documentation](modeling_mt5.py_docs.md)

### `models.bart.modeling_bart.BartModel.forward`

Occurrences: 2

Context: ..._.__name__}"             )          # Copied from models.bart.modeling_bart.BartModel.forward different to other models, MT5 automatically crea...

[View in documentation](modeling_mt5.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_mt5.py_docs.md)

### `n_heads`

Occurrences: 10

Context: ...elf.key_value_proj_dim = config.d_kv         self.n_heads = config.num_heads         self.dropout = config....

[View in documentation](modeling_mt5.py_docs.md)

### `new_embeddings`

Occurrences: 17

Context: ...nting = False      def set_input_embeddings(self, new_embeddings):         self.embed_tokens = new_embeddings     ...

[View in documentation](modeling_mt5.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ...         )          shifted_input_ids = input_ids.new_zeros(input_ids.shape)         shifted_input_ids[..., 1...

[View in documentation](modeling_mt5.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...        }         return dummy_inputs      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_mt5.py_docs.md)

### `normed_hidden_states`

Occurrences: 4

Context: ...alse,         cache_position=None,     ):         normed_hidden_states = self.layer_norm(hidden_states)         attentio...

[View in documentation](modeling_mt5.py_docs.md)

### `num_buckets`

Occurrences: 9

Context: ...ion_bucket(relative_position, bidirectional=True, num_buckets=32, max_distance=128):         """         Adapte...

[View in documentation](modeling_mt5.py_docs.md)

### `num_decoder_layers`

Occurrences: 3

Context: ... False         decoder_config.num_layers = config.num_decoder_layers         self.decoder = MT5Stack(decoder_config)  ...

[View in documentation](modeling_mt5.py_docs.md)

### `num_heads`

Occurrences: 4

Context: ...j_dim = config.d_kv         self.n_heads = config.num_heads         self.dropout = config.dropout_rate       ...

[View in documentation](modeling_mt5.py_docs.md)

### `num_labels`

Occurrences: 15

Context: ... self.out_proj = nn.Linear(config.d_model, config.num_labels)      def forward(self, hidden_states: torch.Tens...

[View in documentation](modeling_mt5.py_docs.md)

### `num_layers`

Occurrences: 4

Context: ...=bool(i == 0), layer_idx=i) for i in range(config.num_layers)]         )         self.final_layer_norm = MT5La...

[View in documentation](modeling_mt5.py_docs.md)

### `out_proj`

Occurrences: 6

Context: ...Dropout(p=config.classifier_dropout)         self.out_proj = nn.Linear(config.d_model, config.num_labels)   ...

[View in documentation](modeling_mt5.py_docs.md)

### `output_attentions`

Occurrences: 48

Context: ...ery_length=None,         use_cache=False,         output_attentions=False,         cache_position=None,     ):       ...

[View in documentation](modeling_mt5.py_docs.md)

### `output_hidden_states`

Occurrences: 32

Context: ...che=None,         output_attentions=None,         output_hidden_states=None,         return_dict=None,         cache_pos...

[View in documentation](modeling_mt5.py_docs.md)

### `pad_token_id`

Occurrences: 11

Context: ...n_id = self.config.decoder_start_token_id         pad_token_id = self.config.pad_token_id          if decoder_st...

[View in documentation](modeling_mt5.py_docs.md)

### `past_key_values`

Occurrences: 60

Context: ..._states=None,         position_bias=None,         past_key_values=None,         query_length=None,         use_cach...

[View in documentation](modeling_mt5.py_docs.md)

### `past_key_values_length`

Occurrences: 3

Context: ...place             past_key_values = None          past_key_values_length = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_mt5.py_docs.md)

### `position_bias`

Occurrences: 24

Context: ...mask=None,         key_value_states=None,         position_bias=None,         past_key_values=None,         query...

[View in documentation](modeling_mt5.py_docs.md)

### `position_bias_masked`

Occurrences: 2

Context: ...ition_bias = position_bias + causal_mask          position_bias_masked = position_bias         scores += position_bias_m...

[View in documentation](modeling_mt5.py_docs.md)

### `post_init`

Occurrences: 7

Context: ...e weights and apply final processing         self.post_init()         self.gradient_checkpointing = False    ...

[View in documentation](modeling_mt5.py_docs.md)

### `prepare_decoder_input_ids_from_labels`

Occurrences: 2

Context: ....models.t5.modeling_t5.T5ForConditionalGeneration.prepare_decoder_input_ids_from_labels     def prepare_decoder_input_ids_from_labels(sel...

[View in documentation](modeling_mt5.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...bels.to(logits.device)             if self.config.problem_type is None:                 if self.config.num_label...

[View in documentation](modeling_mt5.py_docs.md)

### `qa_outputs`

Occurrences: 5

Context: ...std=factor * 1.0)             if hasattr(module, "qa_outputs"):                 init.normal_(module.qa_outputs...

[View in documentation](modeling_mt5.py_docs.md)

### `query_length`

Occurrences: 13

Context: ...turn relative_buckets      def compute_bias(self, query_length, key_length, device=None, cache_position=None):  ...

[View in documentation](modeling_mt5.py_docs.md)

### `query_position`

Occurrences: 1

Context: ... position is defined as         memory_position - query_position, i.e. the distance in tokens from the attending p...

[View in documentation](modeling_mt5.py_docs.md)

### `query_states`

Occurrences: 5

Context: ...attention = key_value_states is not None          query_states = self.q(hidden_states)         query_states = qu...

[View in documentation](modeling_mt5.py_docs.md)

### `real_seq_length`

Occurrences: 2

Context: ...eal length of queries (aka with past)             real_seq_length = query_length if query_length is not None else c...

[View in documentation](modeling_mt5.py_docs.md)

### `relative_attention_bias`

Occurrences: 8

Context: ...elf.has_relative_attention_bias:             self.relative_attention_bias = nn.Embedding(self.relative_attention_num_bucket...

[View in documentation](modeling_mt5.py_docs.md)

### `relative_attention_max_distance`

Occurrences: 3

Context: ...onfig.relative_attention_num_buckets         self.relative_attention_max_distance = config.relative_attention_max_distance         ...

[View in documentation](modeling_mt5.py_docs.md)

### `relative_attention_num_buckets`

Occurrences: 4

Context: ...n_bias = has_relative_attention_bias         self.relative_attention_num_buckets = config.relative_attention_num_buckets         s...

[View in documentation](modeling_mt5.py_docs.md)

### `relative_buckets`

Occurrences: 4

Context: ...in the range [0, num_buckets)         """         relative_buckets = 0         if bidirectional:             num_buc...

[View in documentation](modeling_mt5.py_docs.md)

### `relative_position`

Occurrences: 16

Context: ...  @staticmethod     def _relative_position_bucket(relative_position, bidirectional=True, num_buckets=32, max_distance...

[View in documentation](modeling_mt5.py_docs.md)

### `relative_position_bucket`

Occurrences: 2

Context: ...ition  # shape (query_length, key_length)         relative_position_bucket = self._relative_position_bucket(             rel...

[View in documentation](modeling_mt5.py_docs.md)

### `relative_position_if_large`

Occurrences: 5

Context: ...gger bins in positions up to max_distance         relative_position_if_large = max_exact + (             torch.log(relative_po...

[View in documentation](modeling_mt5.py_docs.md)

### `relative_positions`

Occurrences: 1

Context: ...e_position and larger buckets for larger absolute relative_positions. All relative         positions >=max_distance ma...

[View in documentation](modeling_mt5.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ... self.training:                     position_bias.requires_grad = True             else:                 position...

[View in documentation](modeling_mt5.py_docs.md)

### `return_dict`

Occurrences: 61

Context: ...e=False,         output_attentions=False,         return_dict=True,         cache_position=None,     ):        ...

[View in documentation](modeling_mt5.py_docs.md)

### `return_tensors`

Occurrences: 10

Context: ...g in Syrien."     >>> inputs = tokenizer(article, return_tensors="pt")     >>> labels = tokenizer(text_target=summ...

[View in documentation](modeling_mt5.py_docs.md)

### `self_attention_cache`

Occurrences: 2

Context: ...           curr_past_key_values = past_key_values.self_attention_cache         else:             curr_past_key_values = ...

[View in documentation](modeling_mt5.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...True,         cache_position=None,     ):         self_attention_outputs = self.layer[0](             hidden_states,      ...

[View in documentation](modeling_mt5.py_docs.md)

### `sentence_representation`

Occurrences: 2

Context: ...e, _, hidden_size = sequence_output.shape         sentence_representation = sequence_output[eos_mask, :].view(batch_size, -...

[View in documentation](modeling_mt5.py_docs.md)

### `seq_length`

Occurrences: 8

Context: ...tes).         """         # Input is (batch_size, seq_length, dim)         # Mask is (batch_size, 1, 1, key_le...

[View in documentation](modeling_mt5.py_docs.md)

### `sequence_length`

Occurrences: 7

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):             Indices of input sequence tokens ...

[View in documentation](modeling_mt5.py_docs.md)

### `sequence_output`

Occurrences: 10

Context: ...cache_position=cache_position,         )          sequence_output = decoder_outputs[0]          if self.config.tie_...

[View in documentation](modeling_mt5.py_docs.md)

### `set_input_embeddings`

Occurrences: 15

Context: ...     self.gradient_checkpointing = False      def set_input_embeddings(self, new_embeddings):         self.embed_tokens ...

[View in documentation](modeling_mt5.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ...ocs for more information."             )          shifted_input_ids = input_ids.new_zeros(input_ids.shape)         sh...

[View in documentation](modeling_mt5.py_docs.md)

### `shifting`

Occurrences: 1

Context: ...ds is None:             # get decoder inputs from shifting lm labels to the right             decoder_input_...

[View in documentation](modeling_mt5.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_mt5.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...s)         >>> print(tokenizer.decode(outputs[0], skip_special_tokens=True))         >>> # studies have shown that owni...

[View in documentation](modeling_mt5.py_docs.md)

### `start_logits`

Occurrences: 9

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_mt5.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_mt5.py_docs.md)

### `start_positions`

Occurrences: 9

Context: ...ional[tuple[tuple[torch.Tensor]]] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_mt5.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...5Config     base_model_prefix = "transformer"     supports_gradient_checkpointing = True     _can_compile_fullgraph = True      _no...

[View in documentation](modeling_mt5.py_docs.md)

### `target_sequence_length`

Occurrences: 8

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):             Indices of decoder in...

[View in documentation](modeling_mt5.py_docs.md)

### `text_target`

Occurrences: 2

Context: ..., return_tensors="pt")     >>> labels = tokenizer(text_target=summary, return_tensors="pt")      >>> outputs = ...

[View in documentation](modeling_mt5.py_docs.md)

### `tie_encoder_decoder`

Occurrences: 6

Context: ...r_config.use_cache = False         encoder_config.tie_encoder_decoder = False         self.encoder = MT5Stack(encoder_c...

[View in documentation](modeling_mt5.py_docs.md)

### `tie_word_embeddings`

Occurrences: 2

Context: ...if hasattr(module, "lm_head") and not self.config.tie_word_embeddings:                 init.normal_(module.lm_head.weig...

[View in documentation](modeling_mt5.py_docs.md)

### `torch`

Occurrences: 122

Context: ...t math from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_mt5.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_mt5.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_mt5.py_docs.md)

### `transformer_layers`

Occurrences: 1

Context: ...e60475d59f95ed6b5be3d/mesh_tensorflow/transformer/transformer_layers.py#L593          Translate relative position to a...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers`

Occurrences: 41

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.t5.modeling_t5.T5LayerNorm with T5->MT5 cl...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5Attention`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.t5.modeling_t5.T5Attention with T5->MT5 class MT5Attention(nn.Module):     d...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5Block`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.t5.modeling_t5.T5Block with T5->MT5 class MT5Block(GradientCheckpointing...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ClassificationHead`

Occurrences: 1

Context: ... bias), (cross-attention weights)   # Copied from transformers.models.t5.modeling_t5.T5ClassificationHead with T5->MT5 class MT5ClassificationHead(nn.Modul...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5DenseActDense`

Occurrences: 1

Context: ...eturn self.weight * hidden_states   # Copied from transformers.models.t5.modeling_t5.T5DenseActDense with T5->MT5 class MT5DenseActDense(nn.Module):  ...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5DenseGatedActDense`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.t5.modeling_t5.T5DenseGatedActDense with T5->MT5 class MT5DenseGatedActDense(nn.Modul...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5EncoderModel.__init__`

Occurrences: 1

Context: ...eight": "shared.weight",     }      # Copied from transformers.models.t5.modeling_t5.T5EncoderModel.__init__ with T5->MT5     def __init__(self, config: MT5Co...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5EncoderModel.forward`

Occurrences: 1

Context: ...lf.encoder      @auto_docstring     # Copied from transformers.models.t5.modeling_t5.T5EncoderModel.forward with google-t5/->google/, T5->MT5, t5->mt5     de...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5EncoderModel.get_encoder`

Occurrences: 1

Context: ...put_embeddings(new_embeddings)      # Copied from transformers.models.t5.modeling_t5.T5EncoderModel.get_encoder     def get_encoder(self):         return self.en...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5EncoderModel.get_input_embeddings`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.t5.modeling_t5.T5EncoderModel.get_input_embeddings     def get_input_embeddings(self):         retur...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5EncoderModel.set_input_embeddings`

Occurrences: 1

Context: ...f):         return self.shared      # Copied from transformers.models.t5.modeling_t5.T5EncoderModel.set_input_embeddings     def set_input_embeddings(self, new_embeddings...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ForConditionalGeneration.__init__`

Occurrences: 1

Context: ...eight": "shared.weight",     }      # Copied from transformers.models.t5.modeling_t5.T5ForConditionalGeneration.__init__ with T5->MT5     def __init__(self, config: MT5Co...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ForConditionalGeneration.forward`

Occurrences: 1

Context: ...lf.encoder      @auto_docstring     # Copied from transformers.models.t5.modeling_t5.T5ForConditionalGeneration.forward with google-t5/->google/, T5->MT5, t5->mt5     de...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ForConditionalGeneration.get_encoder`

Occurrences: 1

Context: ...put_embeddings(new_embeddings)      # Copied from transformers.models.t5.modeling_t5.T5ForConditionalGeneration.get_encoder     def get_encoder(self):         return self.en...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ForConditionalGeneration.prepare_decoder_input_ids_from_labels`

Occurrences: 1

Context: ..._outputs.attentions,         )      # Copied from transformers.models.t5.modeling_t5.T5ForConditionalGeneration.prepare_decoder_input_ids_from_labels     def prepare_decoder_input_ids_from_labels(sel...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ForQuestionAnswering.__init__`

Occurrences: 1

Context: ...eight": "shared.weight",     }      # Copied from transformers.models.t5.modeling_t5.T5ForQuestionAnswering.__init__ with T5->MT5     def __init__(self, config: MT5Co...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ForQuestionAnswering.forward`

Occurrences: 1

Context: ...lf.encoder      @auto_docstring     # Copied from transformers.models.t5.modeling_t5.T5ForQuestionAnswering.forward     def forward(         self,         input_ids:...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ForQuestionAnswering.get_encoder`

Occurrences: 1

Context: ...put_embeddings(new_embeddings)      # Copied from transformers.models.t5.modeling_t5.T5ForQuestionAnswering.get_encoder     def get_encoder(self):         return self.en...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ForQuestionAnswering.get_input_embeddings`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.t5.modeling_t5.T5ForQuestionAnswering.get_input_embeddings     def get_input_embeddings(self):         retur...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ForQuestionAnswering.set_input_embeddings`

Occurrences: 1

Context: ...f):         return self.shared      # Copied from transformers.models.t5.modeling_t5.T5ForQuestionAnswering.set_input_embeddings     def set_input_embeddings(self, new_embeddings...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ForSequenceClassification.__init__`

Occurrences: 1

Context: ...lative_attention_bias.weight"]      # Copied from transformers.models.t5.modeling_t5.T5ForSequenceClassification.__init__ with T5->MT5     def __init__(self, config: MT5Co...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ForSequenceClassification.forward`

Occurrences: 1

Context: ...ost_init()      @auto_docstring     # Copied from transformers.models.t5.modeling_t5.T5ForSequenceClassification.forward with T5->MT5, t5->mt5     def forward(         se...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ForTokenClassification.__init__`

Occurrences: 1

Context: ...sification(MT5PreTrainedModel):     # Copied from transformers.models.t5.modeling_t5.T5ForTokenClassification.__init__ with T5->MT5     def __init__(self, config: MT5Co...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5ForTokenClassification.forward`

Occurrences: 1

Context: ...ost_init()      @auto_docstring     # Copied from transformers.models.t5.modeling_t5.T5ForTokenClassification.forward with T5->MT5     def forward(         self,      ...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5LayerCrossAttention`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.t5.modeling_t5.T5LayerCrossAttention with T5->MT5 class MT5LayerCrossAttention(nn.Modu...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5LayerFF`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.t5.modeling_t5.T5LayerFF with T5->MT5 class MT5LayerFF(nn.Module):     def...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5LayerNorm`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.t5.modeling_t5.T5LayerNorm with T5->MT5 class MT5LayerNorm(nn.Module):     d...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5LayerSelfAttention`

Occurrences: 1

Context: ..._weights,)         return outputs   # Copied from transformers.models.t5.modeling_t5.T5LayerSelfAttention with T5->MT5 class MT5LayerSelfAttention(nn.Modul...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5Model.__init__`

Occurrences: 1

Context: ...eight": "shared.weight",     }      # Copied from transformers.models.t5.modeling_t5.T5Model.__init__ with T5->MT5     def __init__(self, config: MT5Co...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5Model.forward`

Occurrences: 1

Context: ...lf.encoder      @auto_docstring     # Copied from transformers.models.t5.modeling_t5.T5Model.forward with google-t5/->google/, T5->MT5, t5->mt5     de...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5Model.get_encoder`

Occurrences: 1

Context: ...put_embeddings(new_embeddings)      # Copied from transformers.models.t5.modeling_t5.T5Model.get_encoder     def get_encoder(self):         return self.en...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5Model.get_input_embeddings`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.t5.modeling_t5.T5Model.get_input_embeddings     def get_input_embeddings(self):         retur...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5Model.set_input_embeddings`

Occurrences: 1

Context: ...f):         return self.shared      # Copied from transformers.models.t5.modeling_t5.T5Model.set_input_embeddings     def set_input_embeddings(self, new_embeddings...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5PreTrainedModel`

Occurrences: 1

Context: ...urn hidden_states   @auto_docstring # Copied from transformers.models.t5.modeling_t5.T5PreTrainedModel with T5->MT5, t5->mt5 class MT5PreTrainedModel(Pr...

[View in documentation](modeling_mt5.py_docs.md)

### `transformers.models.t5.modeling_t5.T5Stack`

Occurrences: 1

Context: ...         return shifted_input_ids   # Copied from transformers.models.t5.modeling_t5.T5Stack with T5->MT5 class MT5Stack(MT5PreTrainedModel): ...

[View in documentation](modeling_mt5.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...s = nn.functional.softmax(scores.float(), dim=-1).type_as(scores)         attn_weights = nn.functional.drop...

[View in documentation](modeling_mt5.py_docs.md)

### `typing`

Occurrences: 1

Context: ...Torch mT5 model."""  import copy import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_mt5.py_docs.md)

### `unique_consecutive`

Occurrences: 1

Context: ....to(sequence_output.device)          if len(torch.unique_consecutive(eos_mask.sum(1))) > 1:             raise ValueErr...

[View in documentation](modeling_mt5.py_docs.md)

### `use_cache`

Occurrences: 60

Context: ...y_values=None,         query_length=None,         use_cache=False,         output_attentions=False,         c...

[View in documentation](modeling_mt5.py_docs.md)

### `use_return_dict`

Occurrences: 8

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_mt5.py_docs.md)

### `value_states`

Occurrences: 9

Context: ... generated id, we can subsequently re-use all key/value_states from cache                 curr_past_key_values =...

[View in documentation](modeling_mt5.py_docs.md)

### `variance_epsilon`

Occurrences: 2

Context: ...n.Parameter(torch.ones(hidden_size))         self.variance_epsilon = eps      def forward(self, hidden_states):     ...

[View in documentation](modeling_mt5.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...          self.embed_tokens = nn.Embedding(config.vocab_size, config.d_model)         self.is_decoder = config...

[View in documentation](modeling_mt5.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...x is None and self.is_decoder:             logger.warning_once(                 f"Instantiating a decoder {self....

[View in documentation](modeling_mt5.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ...ve_position = -torch.min(relative_position, torch.zeros_like(relative_position))         # now relative_positi...

[View in documentation](modeling_mt5.py_docs.md)

