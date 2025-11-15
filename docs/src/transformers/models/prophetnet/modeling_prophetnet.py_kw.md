# Keywords: modeling_prophetnet.py

**File**: `src/transformers/models/prophetnet/modeling_prophetnet.py`
**Keywords extracted**: 322

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...h.nn import LayerNorm  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_prophetnet.py_docs.md)

### `AutoTokenizer`

Occurrences: 14

Context: ...   ```python         >>> from transformers import AutoTokenizer, ProphetNetEncoder         >>> import torch      ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_prophetnet.py_docs.md)

### `BertTokenizer`

Occurrences: 2

Context: ...er framework         >>> from transformers import BertTokenizer, EncoderDecoderModel, AutoTokenizer         >>> i...

[View in documentation](modeling_prophetnet.py_docs.md)

### `BoolTensor`

Occurrences: 4

Context: ...e,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         encoder_outputs: Optional[tuple]...

[View in documentation](modeling_prophetnet.py_docs.md)

### `Cache`

Occurrences: 19

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_prophetnet.py_docs.md)

### `DynamicCache`

Occurrences: 4

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_prophetnet.py_docs.md)

### `EncoderDecoder`

Occurrences: 1

Context: ...logits          >>> # Model can also be used with EncoderDecoder framework         >>> from transformers import Be...

[View in documentation](modeling_prophetnet.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 6

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_prophetnet.py_docs.md)

### `EncoderDecoderModel`

Occurrences: 2

Context: ...      >>> from transformers import BertTokenizer, EncoderDecoderModel, AutoTokenizer         >>> import torch          ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `FloatTensor`

Occurrences: 66

Context: ...qLMOutput(ModelOutput):     r"""     loss (`torch.FloatTensor` of shape `(1,)`, *optional*, returned when `labe...

[View in documentation](modeling_prophetnet.py_docs.md)

### `FutureWarning`

Occurrences: 2

Context: ...attentions`"             " instead.",             FutureWarning,         )         return self.cross_attentions  ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `GenerationMixin`

Occurrences: 4

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_prophetnet.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...rt GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput f...

[View in documentation](modeling_prophetnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...-8 # Copyright 2020 The Microsoft Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_prophetnet.py_docs.md)

### `LayerNorm`

Occurrences: 8

Context: ...from torch import Tensor, nn from torch.nn import LayerNorm  from ...activations import ACT2FN from ...cache_...

[View in documentation](modeling_prophetnet.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ...]:         r"""         decoder_input_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`,...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ModelOutput`

Occurrences: 5

Context: ...utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from .configuration_prop...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...orm(config.hidden_size)          self.layers = nn.ModuleList([ProphetNetEncoderLayer(config) for _ in range(co...

[View in documentation](modeling_prophetnet.py_docs.md)

### `Optional`

Occurrences: 106

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import Tensor, nn...

[View in documentation](modeling_prophetnet.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ort BaseModelOutput from ...modeling_utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_prophetnet.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ProphetNet`

Occurrences: 8

Context: ...s and # limitations under the License. """PyTorch ProphetNet model, ported from ProphetNet repo(fairsequery_st...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ProphetNetAttention`

Occurrences: 3

Context: ...     return super().forward(position_ids)   class ProphetNetAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ProphetNetConfig`

Occurrences: 14

Context: ...ng, logging from .configuration_prophetnet import ProphetNetConfig   logger = logging.get_logger(__name__)   def sof...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ProphetNetDecoder`

Occurrences: 6

Context: ...oder part of the ProphetNetModel.     """ ) class ProphetNetDecoder(ProphetNetPreTrainedModel):     def __init__(self...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ProphetNetDecoderLMOutput`

Occurrences: 3

Context: ...to speed up sequential decoding).     """ ) class ProphetNetDecoderLMOutput(ModelOutput):     r"""     ngram_hidden_states (`...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ProphetNetDecoderLayer`

Occurrences: 2

Context: ...= (attn_weights,)          return outputs   class ProphetNetDecoderLayer(GradientCheckpointingLayer):     """     Decoder ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ProphetNetDecoderModelOutput`

Occurrences: 3

Context: ...to speed up sequential decoding).     """ ) class ProphetNetDecoderModelOutput(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ProphetNetDecoderWrapper`

Occurrences: 2

Context: ...uper().__init__(config)         self.prophetnet = ProphetNetDecoderWrapper(config)          self.padding_idx = config.pad_to...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ProphetNetEncoder`

Occurrences: 5

Context: ...oder part of the ProphetNetModel.     """ ) class ProphetNetEncoder(ProphetNetPreTrainedModel):     def __init__(self...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ProphetNetEncoderLayer`

Occurrences: 2

Context: ...   return predict_relative_pos_embeddings   class ProphetNetEncoderLayer(GradientCheckpointingLayer):     """     Encoder ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ProphetNetFeedForward`

Occurrences: 3

Context: ...return attn_output, attn_weights_reshaped   class ProphetNetFeedForward(nn.Module):     """     This is the residual two ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ProphetNetForCausalLM`

Occurrences: 5

Context: ... The model can be used for causal     """ ) class ProphetNetForCausalLM(ProphetNetPreTrainedModel, GenerationMixin):     ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ProphetNetForConditionalGeneration`

Occurrences: 4

Context: ...ed for sequence generation tasks.     """ ) class ProphetNetForConditionalGeneration(ProphetNetPreTrainedModel, GenerationMixin):     ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ProphetNetModel`

Occurrences: 8

Context: ..._intro="""     The standalone encoder part of the ProphetNetModel.     """ ) class ProphetNetEncoder(ProphetNetPreT...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ProphetNetNgramSelfAttention`

Occurrences: 2

Context: ...lf.training)         return hidden_states   class ProphetNetNgramSelfAttention(nn.Module):     def __init__(self, config: Prophe...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ProphetNetPositionalEmbeddings`

Occurrences: 3

Context: ...values"          return shifted_input_ids   class ProphetNetPositionalEmbeddings(nn.Embedding):     """     This module learns pos...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ProphetNetPreTrainedModel`

Occurrences: 8

Context: ...orch.FloatTensor]] = None   @auto_docstring class ProphetNetPreTrainedModel(PreTrainedModel):     config: ProphetNetConfig   ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ProphetNetSeq2SeqLMOutput`

Occurrences: 3

Context: ...sequence language models outputs.     """ ) class ProphetNetSeq2SeqLMOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ProphetNetSeq2SeqModelOutput`

Occurrences: 3

Context: ...speed up sequential     decoding.     """ ) class ProphetNetSeq2SeqModelOutput(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_prophetnet.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch ProphetNet model, ported from ProphetNet repo(fai...

[View in documentation](modeling_prophetnet.py_docs.md)

### `SoftMax`

Occurrences: 4

Context: ... (scores for each vocabulary token before         SoftMax).     logits_ngram (`torch.FloatTensor` of shape ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `Tensor`

Occurrences: 37

Context: ...t Optional, Union  import torch from torch import Tensor, nn from torch.nn import LayerNorm  from ...activ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...ights.size() != expected_shape:             raise ValueError(f"Attention weights should have size {expected_sh...

[View in documentation](modeling_prophetnet.py_docs.md)

### `__init__`

Occurrences: 24

Context: ...sed to     the forward function.     """      def __init__(self, config: ProphetNetConfig) -> None:         ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `_compute_loss`

Occurrences: 4

Context: ...   if labels is not None:             loss = self._compute_loss(predict_logits, labels)          if not return_di...

[View in documentation](modeling_prophetnet.py_docs.md)

### `_forward`

Occurrences: 2

Context: ...er().forward(position_ids), position_ids      def _forward(self, position_ids):         return super().forwa...

[View in documentation](modeling_prophetnet.py_docs.md)

### `_shape`

Occurrences: 4

Context: ... runtime         self.onnx_trace = False      def _shape(self, tensor, seq_len, batch_size):         retur...

[View in documentation](modeling_prophetnet.py_docs.md)

### `_shift_right`

Occurrences: 3

Context: ...  supports_gradient_checkpointing = True      def _shift_right(self, input_ids):         decoder_start_token_id ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `activation_dropout`

Occurrences: 3

Context: ....Linear(ffn_dim, config.hidden_size)         self.activation_dropout = config.activation_dropout         self.dropout ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...im: int):         super().__init__()         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_prophetnet.py_docs.md)

### `activation_function`

Occurrences: 1

Context: ...it__()         self.activation_fn = ACT2FN[config.activation_function]         self.intermediate = nn.Linear(config.hid...

[View in documentation](modeling_prophetnet.py_docs.md)

### `add_cross_attention`

Occurrences: 4

Context: ...)          # 2nd residual block         if config.add_cross_attention:             self.cross_attn = ProphetNetAttentio...

[View in documentation](modeling_prophetnet.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `all_cross_attns`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attns = () if output_attentions and self.config.add_cro...

[View in documentation](modeling_prophetnet.py_docs.md)

### `all_logits`

Occurrences: 6

Context: ... labels)          if not return_dict:             all_logits = tuple(v for v in [logits, logits_ngram] if v is...

[View in documentation](modeling_prophetnet.py_docs.md)

### `all_main_stream_attns`

Occurrences: 4

Context: ...ates and self.config.ngram > 0 else None          all_main_stream_attns = () if output_attentions else None         all_n...

[View in documentation](modeling_prophetnet.py_docs.md)

### `all_main_stream_hidden_states`

Occurrences: 5

Context: ...hidden_states and cache with empty tuples         all_main_stream_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_prophetnet.py_docs.md)

### `all_ngram_stream_attns`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_ngram_stream_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_prophetnet.py_docs.md)

### `all_ngram_stream_hidden_states`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_ngram_stream_hidden_states = () if output_hidden_states and self.config.ngra...

[View in documentation](modeling_prophetnet.py_docs.md)

### `attention_dropout`

Occurrences: 7

Context: ...   hidden_size = config.hidden_size          self.attention_dropout = config.attention_dropout         self.dropout =...

[View in documentation](modeling_prophetnet.py_docs.md)

### `attention_mask`

Occurrences: 56

Context: ..._id)      def forward(self, inputs_shape, device, attention_mask=None, past_key_values=None, position_ids=None):  ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `attention_output`

Occurrences: 4

Context: ...alse,     ):         # 1st residual block         attention_output, attn_weights = self.self_attn(             hidde...

[View in documentation](modeling_prophetnet.py_docs.md)

### `attn_output`

Occurrences: 16

Context: ...        training=self.training,         )         attn_output = torch.einsum("bsij,bsjk->bsik", attn_probs, val...

[View in documentation](modeling_prophetnet.py_docs.md)

### `attn_probs`

Occurrences: 2

Context: ...functional.softmax(attn_weights, dim=-1)          attn_probs = nn.functional.dropout(             attn_weights...

[View in documentation](modeling_prophetnet.py_docs.md)

### `attn_weights`

Occurrences: 21

Context: ... 2)         src_len = key_states.size(2)          attn_weights = torch.einsum("bsij,bsjk->bsik", query_states, k...

[View in documentation](modeling_prophetnet.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 3

Context: ...on_mask         if output_attentions:             attn_weights_reshaped = attn_weights         else:             attn_wei...

[View in documentation](modeling_prophetnet.py_docs.md)

### `auto_docstring`

Occurrences: 16

Context: ...PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from .configuration_prophetnet import Pr...

[View in documentation](modeling_prophetnet.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...reTrainedModel):     config: ProphetNetConfig     base_model_prefix = "prophetnet"     supports_gradient_checkpointin...

[View in documentation](modeling_prophetnet.py_docs.md)

### `batch_size`

Occurrences: 116

Context: ... loss.     logits (`torch.FloatTensor` of shape `(batch_size, decoder_sequence_length, config.vocab_size)`):  ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `bolivia`

Occurrences: 2

Context: ...d received no "         ...     "formal word from bolivia that it was expelling the us ambassador there "  ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `cache`

Occurrences: 7

Context: ...s.Cache`] instance. For more details, see our [kv cache guide](https://huggingface.co/docs/transformers/e...

[View in documentation](modeling_prophetnet.py_docs.md)

### `cache_position`

Occurrences: 20

Context: ...utput_attentions: Optional[bool] = False,         cache_position: Optional[torch.Tensor] = None,     ) -> tuple[Te...

[View in documentation](modeling_prophetnet.py_docs.md)

### `cache_utils`

Occurrences: 5

Context: ...erNorm  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_prophetnet.py_docs.md)

### `causal_mask`

Occurrences: 5

Context: ...ates.shape[:2]          # get causal mask         causal_mask = torch.full(             (seq_length, seq_length...

[View in documentation](modeling_prophetnet.py_docs.md)

### `compute_all_stream_relative_buckets`

Occurrences: 2

Context: ...l_if_large)     return rel_positions_bucket   def compute_all_stream_relative_buckets(num_buckets, max_distance, position_ids):     """...

[View in documentation](modeling_prophetnet.py_docs.md)

### `compute_buffered_relative_buckets`

Occurrences: 2

Context: ...t_relative_position_buckets,             ) = self.compute_buffered_relative_buckets(position_ids)         predicting_stream_pos_embed...

[View in documentation](modeling_prophetnet.py_docs.md)

### `compute_relative_buckets`

Occurrences: 5

Context: ...torch.cat([left_block, right_block], dim=2)   def compute_relative_buckets(num_buckets, max_distance, relative_positions, is...

[View in documentation](modeling_prophetnet.py_docs.md)

### `configuration_prophetnet`

Occurrences: 1

Context: ...import ModelOutput, auto_docstring, logging from .configuration_prophetnet import ProphetNetConfig   logger = logging.get_lo...

[View in documentation](modeling_prophetnet.py_docs.md)

### `copy`

Occurrences: 5

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](modeling_prophetnet.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_prophetnet.py_docs.md)

### `cross_attentions`

Occurrences: 16

Context: ...ns: Optional[tuple[torch.FloatTensor]] = None     cross_attentions: Optional[tuple[torch.FloatTensor]] = None     en...

[View in documentation](modeling_prophetnet.py_docs.md)

### `cross_attn`

Occurrences: 2

Context: ...  if config.add_cross_attention:             self.cross_attn = ProphetNetAttention(config, config.num_decoder_...

[View in documentation](modeling_prophetnet.py_docs.md)

### `cross_attn_layer_norm`

Occurrences: 2

Context: ...tion_heads, layer_idx=layer_idx)             self.cross_attn_layer_norm = LayerNorm(config.hidden_size)          # 3rd re...

[View in documentation](modeling_prophetnet.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ...(hidden_states + ngram_attention_output)          cross_attn_weights = None         if encoder_hidden_states is not No...

[View in documentation](modeling_prophetnet.py_docs.md)

### `curr_past_key_values`

Occurrences: 9

Context: ...l key/value_states from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_prophetnet.py_docs.md)

### `custom_intro`

Occurrences: 8

Context: ...osition_buckets   @dataclass @auto_docstring(     custom_intro="""     Base class for sequence-to-sequence langu...

[View in documentation](modeling_prophetnet.py_docs.md)

### `dataclass`

Occurrences: 5

Context: ...port math import warnings from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ..."""  import copy import math import warnings from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_prophetnet.py_docs.md)

### `dec_attn`

Occurrences: 2

Context: ...ts of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(         ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `dec_features`

Occurrences: 2

Context: ...        )          # decoder outputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         d...

[View in documentation](modeling_prophetnet.py_docs.md)

### `dec_hidden`

Occurrences: 2

Context: ...tputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder...

[View in documentation](modeling_prophetnet.py_docs.md)

### `decoder_attention_mask`

Occurrences: 7

Context: ...input_ids: Optional[torch.Tensor] = None,         decoder_attention_mask: Optional[torch.BoolTensor] = None,         encod...

[View in documentation](modeling_prophetnet.py_docs.md)

### `decoder_attentions`

Occurrences: 5

Context: ...es: Optional[tuple[torch.FloatTensor]] = None     decoder_attentions: Optional[tuple[torch.FloatTensor]] = None     de...

[View in documentation](modeling_prophetnet.py_docs.md)

### `decoder_cached_states`

Occurrences: 1

Context: ...put_ids = input_ids[:, -1:]         # first step, decoder_cached_states are empty         model_inputs = {             "i...

[View in documentation](modeling_prophetnet.py_docs.md)

### `decoder_config`

Occurrences: 3

Context: ...oder = ProphetNetEncoder(encoder_config)          decoder_config = copy.deepcopy(config)         decoder_config.is...

[View in documentation](modeling_prophetnet.py_docs.md)

### `decoder_cross_attentions`

Occurrences: 4

Context: ...torch.FloatTensor]] = None      @property     def decoder_cross_attentions(self):         warnings.warn(             "`decod...

[View in documentation](modeling_prophetnet.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 1

Context: ...ed_forward = ProphetNetFeedForward(config, config.decoder_ffn_dim)         self.feed_forward_layer_norm = LayerNorm...

[View in documentation](modeling_prophetnet.py_docs.md)

### `decoder_hidden_states`

Occurrences: 5

Context: ...e     past_key_values: Optional[Cache] = None     decoder_hidden_states: Optional[tuple[torch.FloatTensor]] = None     de...

[View in documentation](modeling_prophetnet.py_docs.md)

### `decoder_input_ids`

Occurrences: 27

Context: ...ds is None:             raise ValueError("Either `decoder_input_ids` or `decoder_inputs_embeds` has to be passed.")  ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 9

Context: ... raise ValueError("Either `decoder_input_ids` or `decoder_inputs_embeds` has to be passed.")         elif input_ids is no...

[View in documentation](modeling_prophetnet.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...g.add_cross_attention else None          for idx, decoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_prophetnet.py_docs.md)

### `decoder_ngram_attentions`

Occurrences: 7

Context: ...r plus the initial embedding         outputs.     decoder_ngram_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_prophetnet.py_docs.md)

### `decoder_ngram_hidden_states`

Occurrences: 7

Context: ...lues` input) to speed up sequential decoding.     decoder_ngram_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_prophetnet.py_docs.md)

### `decoder_outputs`

Occurrences: 10

Context: ...s, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modeling_prophetnet.py_docs.md)

### `decoder_sequence_length`

Occurrences: 21

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, decoder_sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `decoder_start_token_id`

Occurrences: 5

Context: ...e      def _shift_right(self, input_ids):         decoder_start_token_id = self.config.decoder_start_token_id         pad_...

[View in documentation](modeling_prophetnet.py_docs.md)

### `disable_ngram_loss`

Occurrences: 6

Context: ...lf.padding_idx = config.pad_token_id         self.disable_ngram_loss = config.disable_ngram_loss          self.lm_head...

[View in documentation](modeling_prophetnet.py_docs.md)

### `embeddings_layer_norm`

Occurrences: 5

Context: ...ophetNetPositionalEmbeddings(config)         self.embeddings_layer_norm = LayerNorm(config.hidden_size)          self.lay...

[View in documentation](modeling_prophetnet.py_docs.md)

### `encoder_attention_mask`

Occurrences: 7

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_prophetnet.py_docs.md)

### `encoder_attentions`

Occurrences: 5

Context: ...es: Optional[tuple[torch.FloatTensor]] = None     encoder_attentions: Optional[tuple[torch.FloatTensor]] = None      @...

[View in documentation](modeling_prophetnet.py_docs.md)

### `encoder_attn_mask`

Occurrences: 3

Context: ...None,         encoder_hidden_states=None,         encoder_attn_mask=None,         extended_predict_attention_mask=Non...

[View in documentation](modeling_prophetnet.py_docs.md)

### `encoder_config`

Occurrences: 3

Context: ...n_size, padding_idx=config.pad_token_id)          encoder_config = copy.deepcopy(config)         encoder_config.us...

[View in documentation](modeling_prophetnet.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 1

Context: ...ed_forward = ProphetNetFeedForward(config, config.encoder_ffn_dim)         self.feed_forward_layer_norm = LayerNorm...

[View in documentation](modeling_prophetnet.py_docs.md)

### `encoder_hidden_states`

Occurrences: 22

Context: ...den_state: Optional[torch.FloatTensor] = None     encoder_hidden_states: Optional[tuple[torch.FloatTensor]] = None     en...

[View in documentation](modeling_prophetnet.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 7

Context: ...weighted average in the self-attention heads.     encoder_last_hidden_state (`torch.FloatTensor` of shape `(batch_size, encod...

[View in documentation](modeling_prophetnet.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ... if output_attentions else None          for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_prophetnet.py_docs.md)

### `encoder_outputs`

Occurrences: 12

Context: ..._mask: Optional[torch.BoolTensor] = None,         encoder_outputs: Optional[tuple] = None,         past_key_values:...

[View in documentation](modeling_prophetnet.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...state (`torch.FloatTensor` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):         Sequence of ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...oder-input-ids)              ProphetNet uses the `eos_token_id` as the starting token for `decoder_input_ids` ge...

[View in documentation](modeling_prophetnet.py_docs.md)

### `eps_i`

Occurrences: 4

Context: ...    smooth_loss = smooth_loss.mean()              eps_i = self.config.eps / lprobs.size(-1)             l...

[View in documentation](modeling_prophetnet.py_docs.md)

### `expected_shape`

Occurrences: 9

Context: ...query_states, key_states.transpose(2, 3))         expected_shape = (batch_size, self.num_attn_heads, tgt_len, src_...

[View in documentation](modeling_prophetnet.py_docs.md)

### `expend_targets`

Occurrences: 8

Context: ...self, logits, labels, ignore_index=-100):         expend_targets = labels.new_zeros(self.config.ngram, labels.size...

[View in documentation](modeling_prophetnet.py_docs.md)

### `extended_attention_mask`

Occurrences: 20

Context: ...       if attention_mask is not None:             extended_attention_mask = (                 1.0 - attention_mask[:, None,...

[View in documentation](modeling_prophetnet.py_docs.md)

### `extended_causal_mask`

Occurrences: 3

Context: ...causal_mask = torch.triu(causal_mask, 1)          extended_causal_mask = causal_mask[:seq_length, :seq_length][None, Non...

[View in documentation](modeling_prophetnet.py_docs.md)

### `extended_encoder_attention_mask`

Occurrences: 5

Context: ...f encoder_attention_mask is not None:             extended_encoder_attention_mask = (                 1.0 - encoder_attention_mask[...

[View in documentation](modeling_prophetnet.py_docs.md)

### `extended_predict_attention_mask`

Occurrences: 17

Context: ...che] = None,         attention_mask=None,         extended_predict_attention_mask=None,         main_relative_position_buckets=None...

[View in documentation](modeling_prophetnet.py_docs.md)

### `extended_predict_causal_mask`

Occurrences: 3

Context: ...         ],             dim=-1,         )         extended_predict_causal_mask = predict_causal_mask[None, None, :, :, :].expand...

[View in documentation](modeling_prophetnet.py_docs.md)

### `fairsequery_states`

Occurrences: 1

Context: ...rch ProphetNet model, ported from ProphetNet repo(fairsequery_states version)."""  import copy import math import warn...

[View in documentation](modeling_prophetnet.py_docs.md)

### `feed_forward`

Occurrences: 4

Context: ..._size)          # 2nd residual block         self.feed_forward = ProphetNetFeedForward(config, config.encoder_ff...

[View in documentation](modeling_prophetnet.py_docs.md)

### `feed_forward_layer_norm`

Occurrences: 4

Context: ...ward(config, config.encoder_ffn_dim)         self.feed_forward_layer_norm = LayerNorm(config.hidden_size)      def forward(...

[View in documentation](modeling_prophetnet.py_docs.md)

### `feed_forward_output`

Occurrences: 4

Context: ...den_states)          # 2nd residual block         feed_forward_output = self.feed_forward(hidden_states)         hidden...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ffn_dim`

Occurrences: 3

Context: ...     def __init__(self, config: ProphetNetConfig, ffn_dim: int):         super().__init__()         self.ac...

[View in documentation](modeling_prophetnet.py_docs.md)

### `fill_diagonal_`

Occurrences: 1

Context: ... in range(ngram):         right_block[stream_idx].fill_diagonal_(0, wrap=False)         left_block[stream_idx].tri...

[View in documentation](modeling_prophetnet.py_docs.md)

### `forward`

Occurrences: 16

Context: ...he appropriate position ids are passed to     the forward function.     """      def __init__(self, config:...

[View in documentation](modeling_prophetnet.py_docs.md)

### `from`

Occurrences: 25

Context: ... the License. """PyTorch ProphetNet model, ported from ProphetNet repo(fairsequery_states version)."""  ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `from_encoder_decoder_pretrained`

Occurrences: 1

Context: ...uncased")         >>> model = EncoderDecoderModel.from_encoder_decoder_pretrained(         ...     "google-bert/bert-large-uncased"...

[View in documentation](modeling_prophetnet.py_docs.md)

### `from_pretrained`

Occurrences: 12

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("microsoft/prophetnet-large-uncased")         >>>...

[View in documentation](modeling_prophetnet.py_docs.md)

### `get_decoder`

Occurrences: 2

Context: ...:         return self.prophetnet.encoder      def get_decoder(self):         return self.prophetnet.decoder   @...

[View in documentation](modeling_prophetnet.py_docs.md)

### `get_encoder`

Occurrences: 2

Context: ...r.word_embeddings = self.word_embeddings      def get_encoder(self):         return self.encoder      @auto_doc...

[View in documentation](modeling_prophetnet.py_docs.md)

### `get_input_embeddings`

Occurrences: 5

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.word_embeddings      d...

[View in documentation](modeling_prophetnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...hetnet import ProphetNetConfig   logger = logging.get_logger(__name__)   def softmax(hidden_state, dim, onnx_t...

[View in documentation](modeling_prophetnet.py_docs.md)

### `get_main_relative_pos_embeddings`

Occurrences: 2

Context: ...tails         main_relative_pos_embeddings = self.get_main_relative_pos_embeddings(             main_hidden_states, main_attn_weight...

[View in documentation](modeling_prophetnet.py_docs.md)

### `get_predict_relative_pos_embeddings`

Occurrences: 2

Context: ...s]         predict_relative_pos_embeddings = self.get_predict_relative_pos_embeddings(             predict_hidden_states, predict_attn_...

[View in documentation](modeling_prophetnet.py_docs.md)

### `get_seq_length`

Occurrences: 4

Context: ...f past_key_values is not None and past_key_values.get_seq_length() != 0:                 # position_ids is the sam...

[View in documentation](modeling_prophetnet.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ... range(config.num_encoder_layers)])          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_prophetnet.py_docs.md)

### `head_dim`

Occurrences: 15

Context: ...self.num_attn_heads = num_attn_heads         self.head_dim = hidden_size // num_attn_heads         self.laye...

[View in documentation](modeling_prophetnet.py_docs.md)

### `head_dimesion`

Occurrences: 12

Context: ...    # [batch_size, number_heads, sequence_length, head_dimesion]         # x [batch_size, number_heads, head_dime...

[View in documentation](modeling_prophetnet.py_docs.md)

### `hidden_size`

Occurrences: 71

Context: ...pe `(batch_size, ngram * decoder_sequence_length, hidden_size)`.          Hidden-states of the predict stream o...

[View in documentation](modeling_prophetnet.py_docs.md)

### `hidden_state`

Occurrences: 3

Context: ...gger = logging.get_logger(__name__)   def softmax(hidden_state, dim, onnx_trace=False):     if onnx_trace:      ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `hidden_states`

Occurrences: 109

Context: ...e     past_key_values: Optional[Cache] = None     hidden_states: Optional[tuple[torch.FloatTensor]] = None     hi...

[View in documentation](modeling_prophetnet.py_docs.md)

### `hidden_states_list`

Occurrences: 3

Context: ...chunk into main stream and predict stream         hidden_states_list = hidden_states.chunk(1 + self.ngram, dim=1)     ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `hidden_states_ngram`

Occurrences: 8

Context: ...lues` input) to speed up sequential decoding.     hidden_states_ngram (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_prophetnet.py_docs.md)

### `hidden_states_predict_list`

Occurrences: 2

Context: ...+ self.ngram, dim=2)          main_hidden_states, hidden_states_predict_list = hidden_states_list[0], hidden_states_list[1:]  ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ignore_index`

Occurrences: 6

Context: ...   )      def _compute_loss(self, logits, labels, ignore_index=-100):         expend_targets = labels.new_zeros(...

[View in documentation](modeling_prophetnet.py_docs.md)

### `input_ids`

Occurrences: 53

Context: ..._checkpointing = True      def _shift_right(self, input_ids):         decoder_start_token_id = self.config.de...

[View in documentation](modeling_prophetnet.py_docs.md)

### `inputs_embeds`

Occurrences: 31

Context: ...tion_mask: Optional[torch.Tensor] = None,         inputs_embeds: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_prophetnet.py_docs.md)

### `inputs_shape`

Occurrences: 3

Context: ...size, config.pad_token_id)      def forward(self, inputs_shape, device, attention_mask=None, past_key_values=Non...

[View in documentation](modeling_prophetnet.py_docs.md)

### `inv_relative_positions`

Occurrences: 11

Context: ... buckets. For more detail, see paper.     """     inv_relative_positions = -relative_positions     rel_positions_bucket = ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `is_bidirectional`

Occurrences: 4

Context: ...ts(num_buckets, max_distance, relative_positions, is_bidirectional=False):     """     This function computes indivi...

[View in documentation](modeling_prophetnet.py_docs.md)

### `is_contiguous`

Occurrences: 1

Context: ... that logits is contiguous.         if not logits.is_contiguous():             logits = logits.contiguous()      ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None         assert lis...

[View in documentation](modeling_prophetnet.py_docs.md)

### `is_decoder`

Occurrences: 3

Context: ...ig = copy.deepcopy(config)         decoder_config.is_decoder = True         self.decoder = ProphetNetDecoder(d...

[View in documentation](modeling_prophetnet.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ... encoder_hidden_states is not None or self.config.is_encoder_decoder                 else DynamicCache(config=self.con...

[View in documentation](modeling_prophetnet.py_docs.md)

### `is_small`

Occurrences: 2

Context: ...positions))      max_exact = num_buckets // 2     is_small = torch.lt(inv_relative_positions, max_exact)    ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...oj(hidden_states) / (self.head_dim**0.5)          is_updated = False         if past_key_values is not None:  ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `key_proj`

Occurrences: 4

Context: ...decoder_attention_heads`"         )          self.key_proj = nn.Linear(hidden_size, hidden_size)         sel...

[View in documentation](modeling_prophetnet.py_docs.md)

### `key_sequence_length`

Occurrences: 4

Context: ...ct_relative_position_buckets is None:             key_sequence_length = attn_weights.shape[-1]             assert posit...

[View in documentation](modeling_prophetnet.py_docs.md)

### `key_states`

Occurrences: 14

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_prophetnet.py_docs.md)

### `key_states_list`

Occurrences: 3

Context: ...query_states.chunk(1 + self.ngram, dim=2)         key_states_list = key_states.chunk(1 + self.ngram, dim=2)        ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `key_value_states`

Occurrences: 5

Context: ...ard(         self,         hidden_states,         key_value_states: Optional[Tensor] = None,         attention_mask:...

[View in documentation](modeling_prophetnet.py_docs.md)

### `kv_cache`

Occurrences: 4

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidden-states (k...

[View in documentation](modeling_prophetnet.py_docs.md)

### `last_hidden_state`

Occurrences: 16

Context: ...tNetSeq2SeqModelOutput(ModelOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, decod...

[View in documentation](modeling_prophetnet.py_docs.md)

### `last_hidden_state_ngram`

Occurrences: 11

Context: ...tch_size, 1,         hidden_size)` is output.     last_hidden_state_ngram (`torch.FloatTensor` of shape `(batch_size,ngram ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `last_hidden_states`

Occurrences: 3

Context: ...       >>> outputs = model(**inputs)          >>> last_hidden_states = outputs.last_hidden_state         ```"""       ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `last_hidden_states_ngram`

Occurrences: 1

Context: ...en_state  # main stream hidden states         >>> last_hidden_states_ngram = outputs.last_hidden_state_ngram  # predict hidd...

[View in documentation](modeling_prophetnet.py_docs.md)

### `layer_idx`

Occurrences: 18

Context: ...f, config: ProphetNetConfig, num_attn_heads: int, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_prophetnet.py_docs.md)

### `layer_outputs`

Occurrences: 8

Context: ...der_hidden_states + (hidden_states,)              layer_outputs = encoder_layer(                 hidden_states,  ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `left_block`

Occurrences: 5

Context: ...putes the bias for the predict stream     """     left_block = (         torch.ones((ngram, sequence_length, s...

[View in documentation](modeling_prophetnet.py_docs.md)

### `lm_head`

Occurrences: 6

Context: ...rationMixin):     _tied_weights_keys = {         "lm_head.weight": "prophetnet.word_embeddings.weight",    ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `log_softmax`

Occurrences: 2

Context: ...0, 1).contiguous()         lprobs = nn.functional.log_softmax(             logits.view(-1, logits.size(-1)),   ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `logits_next_token`

Occurrences: 1

Context: ...decoder_input_ids=decoder_input_ids)          >>> logits_next_token = outputs.logits  # logits to predict next token ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `logits_ngram`

Occurrences: 13

Context: ...ach vocabulary token before         SoftMax).     logits_ngram (`torch.FloatTensor` of shape `(batch_size, ngram...

[View in documentation](modeling_prophetnet.py_docs.md)

### `logits_ngram_next_tokens`

Occurrences: 1

Context: ...logits to predict next token as usual         >>> logits_ngram_next_tokens = outputs.logits_ngram  # logits to predict 2nd, ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `main_attn_output`

Occurrences: 6

Context: ...er_heads, sequence_length, head_dimesion]         main_attn_output = torch.einsum("bntc,bncs->bnts", main_attn_probs...

[View in documentation](modeling_prophetnet.py_docs.md)

### `main_attn_probs`

Occurrences: 7

Context: ...hts = main_attn_weights + attention_mask          main_attn_probs = softmax(             main_attn_weights,        ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `main_attn_weights`

Occurrences: 8

Context: ..._heads, sequence_length, sequence_length]         main_attn_weights = torch.einsum("bntc,bncs->bnts", main_query_stat...

[View in documentation](modeling_prophetnet.py_docs.md)

### `main_hidden_states`

Occurrences: 2

Context: ...alue_states.chunk(1 + self.ngram, dim=2)          main_hidden_states, hidden_states_predict_list = hidden_states_list[...

[View in documentation](modeling_prophetnet.py_docs.md)

### `main_key_states`

Occurrences: 5

Context: ...ery_states_list[0], query_states_list[1:]         main_key_states, predict_key_states_list = key_states_list[0], ke...

[View in documentation](modeling_prophetnet.py_docs.md)

### `main_query_states`

Occurrences: 2

Context: ...en_states_list[0], hidden_states_list[1:]         main_query_states, predict_query_states_list = query_states_list[0]...

[View in documentation](modeling_prophetnet.py_docs.md)

### `main_relative_buckets`

Occurrences: 4

Context: ...ons).to(position_ids.device).repeat(1, 1)         main_relative_buckets, predict_relative_buckets = compute_all_stream_re...

[View in documentation](modeling_prophetnet.py_docs.md)

### `main_relative_pos_embeddings`

Occurrences: 6

Context: ... each layer -> see paper for more details         main_relative_pos_embeddings = self.get_main_relative_pos_embeddings(         ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `main_relative_position_buckets`

Occurrences: 22

Context: ...nsqueeze(-1)      # get both position buckets     main_relative_position_buckets = compute_relative_buckets(         num_buckets, ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `main_stream_pos_embed`

Occurrences: 2

Context: ...() if past_key_values is not None else 0          main_stream_pos_embed, position_ids = self.position_embeddings(        ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `main_stream_relative_positions`

Occurrences: 4

Context: ... detail, see paper.     """     # main stream     main_stream_relative_positions = position_ids.unsqueeze(1).repeat(1, position_id...

[View in documentation](modeling_prophetnet.py_docs.md)

### `main_value_states`

Occurrences: 5

Context: ...= key_states_list[0], key_states_list[1:]         main_value_states, predict_value_states_list = value_states_list[0]...

[View in documentation](modeling_prophetnet.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...abels by `pad_token_id`         shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)         ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `math`

Occurrences: 2

Context: ...irsequery_states version)."""  import copy import math import warnings from dataclasses import dataclass...

[View in documentation](modeling_prophetnet.py_docs.md)

### `max_distance`

Occurrences: 5

Context: ...im=2)   def compute_relative_buckets(num_buckets, max_distance, relative_positions, is_bidirectional=False):    ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `max_exact`

Occurrences: 6

Context: ...s, torch.zeros_like(inv_relative_positions))      max_exact = num_buckets // 2     is_small = torch.lt(inv_re...

[View in documentation](modeling_prophetnet.py_docs.md)

### `max_length`

Occurrences: 3

Context: ..., config: ProphetNetConfig) -> None:         self.max_length = config.max_position_embeddings         super()....

[View in documentation](modeling_prophetnet.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...Config) -> None:         self.max_length = config.max_position_embeddings         super().__init__(config.max_position_embe...

[View in documentation](modeling_prophetnet.py_docs.md)

### `max_target_positions`

Occurrences: 7

Context: ...       self.dropout = config.dropout         self.max_target_positions = config.max_position_embeddings          self.wo...

[View in documentation](modeling_prophetnet.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...rst step, decoder_cached_states are empty         model_inputs = {             "input_ids": input_ids,  # encode...

[View in documentation](modeling_prophetnet.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_prophetnet.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput from ...modeling_utils imp...

[View in documentation](modeling_prophetnet.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: .....modeling_outputs import BaseModelOutput from ...modeling_utils import PreTrainedModel from ...utils import Model...

[View in documentation](modeling_prophetnet.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...k is None:             attention_mask = input_ids.new_ones(input_ids.shape)          if past_key_values is n...

[View in documentation](modeling_prophetnet.py_docs.md)

### `new_zeros`

Occurrences: 3

Context: ...o the right         shifted_input_ids = input_ids.new_zeros(input_ids.shape)         shifted_input_ids[..., 1...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ngram_attention_bias`

Occurrences: 2

Context: ...hidden_state, dim=dim, dtype=torch.float32)   def ngram_attention_bias(sequence_length, ngram, device, dtype):     """  ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ngram_attention_output`

Occurrences: 2

Context: ...None,     ):         # 1st residual block         ngram_attention_output, self_attn_weights, self_attn_weights_ngram = sel...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ngram_attentions`

Occurrences: 8

Context: ...r plus the initial embedding         outputs.     ngram_attentions (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ngram_embeddings`

Occurrences: 5

Context: ...phetNetPositionalEmbeddings(config)          self.ngram_embeddings = nn.Embedding(self.ngram, config.hidden_size, No...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ngram_hidden_states`

Occurrences: 4

Context: ...phetNetDecoderLMOutput(ModelOutput):     r"""     ngram_hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ngram_sequence_length`

Occurrences: 5

Context: ...  cache_position=None,     ):         batch_size, ngram_sequence_length, hidden_size = hidden_states.size()         asser...

[View in documentation](modeling_prophetnet.py_docs.md)

### `nll_loss`

Occurrences: 2

Context: ....float32,         )          loss = nn.functional.nll_loss(lprobs, expend_targets.view(-1), reduction="mean"...

[View in documentation](modeling_prophetnet.py_docs.md)

### `non_masked_tokens`

Occurrences: 4

Context: ...s = -lprobs.sum(dim=-1, keepdim=True)             non_masked_tokens = expend_targets.ne(ignore_index).view(-1)       ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `num_attn_heads`

Occurrences: 32

Context: ...nsor` (one for each layer) of shape `(batch_size, num_attn_heads,         decoder_sequence_length, decoder_sequenc...

[View in documentation](modeling_prophetnet.py_docs.md)

### `num_buckets`

Occurrences: 25

Context: ...ght_block], dim=2)   def compute_relative_buckets(num_buckets, max_distance, relative_positions, is_bidirection...

[View in documentation](modeling_prophetnet.py_docs.md)

### `num_decoder_attention_heads`

Occurrences: 7

Context: ...coder_attention_heads` and"             " `config.num_decoder_attention_heads`"         )          self.key_proj = nn.Linear(hi...

[View in documentation](modeling_prophetnet.py_docs.md)

### `num_decoder_layers`

Occurrences: 1

Context: ...rLayer(config, layer_idx=i) for i in range(config.num_decoder_layers)]         )         self.embeddings_layer_norm = ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `num_encoder_attention_heads`

Occurrences: 3

Context: ...`config.hidden_size` must be divisible by `config.num_encoder_attention_heads` and"             " `config.num_decoder_attention...

[View in documentation](modeling_prophetnet.py_docs.md)

### `num_encoder_layers`

Occurrences: 1

Context: ...phetNetEncoderLayer(config) for _ in range(config.num_encoder_layers)])          self.gradient_checkpointing = False  ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `num_heads`

Occurrences: 13

Context: ...obs, main_value_states)         # reshape so that num_heads dim is merged into last `head_dim` axis         m...

[View in documentation](modeling_prophetnet.py_docs.md)

### `num_input_ids`

Occurrences: 2

Context: ... past_key_values.get_seq_length()                 num_input_ids = inputs_shape[1] + prev_num_input_ids           ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `number_heads`

Occurrences: 19

Context: ...       # main attn weights         # [batch_size, number_heads, sequence_length, head_dimesion]         # x [bat...

[View in documentation](modeling_prophetnet.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...     val_if_large = torch.min(val_if_large, torch.ones_like(val_if_large) * (num_buckets - 1)).int()     rel_...

[View in documentation](modeling_prophetnet.py_docs.md)

### `onnx_trace`

Occurrences: 8

Context: ...logger(__name__)   def softmax(hidden_state, dim, onnx_trace=False):     if onnx_trace:         return nn.func...

[View in documentation](modeling_prophetnet.py_docs.md)

### `out_proj`

Occurrences: 5

Context: ...nn.Linear(hidden_size, hidden_size)          self.out_proj = nn.Linear(hidden_size, hidden_size)      def fo...

[View in documentation](modeling_prophetnet.py_docs.md)

### `output_attentions`

Occurrences: 54

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_attentions=True` is passed or when `config.output_attentions...

[View in documentation](modeling_prophetnet.py_docs.md)

### `output_hidden_states`

Occurrences: 42

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_prophetnet.py_docs.md)

### `pad_token_id`

Occurrences: 14

Context: ...n_id = self.config.decoder_start_token_id         pad_token_id = self.config.pad_token_id          assert decode...

[View in documentation](modeling_prophetnet.py_docs.md)

### `padding_idx`

Occurrences: 12

Context: ...ids are ignored by either offsetting     based on padding_idx or by setting padding_idx to None and ensuring th...

[View in documentation](modeling_prophetnet.py_docs.md)

### `past_key_values`

Occurrences: 77

Context: ...ach vocabulary token before         SoftMax).     past_key_values (`Cache`, *optional*, returned when `use_cache=Tr...

[View in documentation](modeling_prophetnet.py_docs.md)

### `past_key_values_length`

Occurrences: 3

Context: ...cCache(config=self.config)             )          past_key_values_length = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_prophetnet.py_docs.md)

### `position_embeddings`

Occurrences: 7

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = ProphetNetPositionalEmbeddings(config)         ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `position_ids`

Occurrences: 50

Context: ...tream_relative_buckets(num_buckets, max_distance, position_ids):     """     This function computes both main an...

[View in documentation](modeling_prophetnet.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_prophetnet.py_docs.md)

### `predict_attn_output`

Occurrences: 8

Context: ...er_heads, sequence_length, head_dimesion]         predict_attn_output = torch.einsum(             "bnhts,bnhsc->bnhtc",...

[View in documentation](modeling_prophetnet.py_docs.md)

### `predict_attn_probs`

Occurrences: 5

Context: ...eights + extended_predict_attention_mask          predict_attn_probs = softmax(             predict_attn_weights,     ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `predict_attn_weights`

Occurrences: 9

Context: ...eads, sequence_length, 2*sequence_length]         predict_attn_weights = torch.einsum("bnhtc,bnhsc->bnhts", (predict_que...

[View in documentation](modeling_prophetnet.py_docs.md)

### `predict_causal_mask`

Occurrences: 6

Context: ...ates.shape[:2]          # get causal mask         predict_causal_mask = ngram_attention_bias(             self.max_targ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `predict_hidden_states`

Occurrences: 2

Context: ...ize, sequence_length, ngram, hidden_size]         predict_hidden_states = torch.stack(hidden_states_predict_list, dim=2) ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `predict_key_states`

Occurrences: 2

Context: ..._heads, 2*sequence_length, head_dimesion]         predict_key_states = torch.stack([torch.cat([main_key_states, key], ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `predict_key_states_list`

Occurrences: 2

Context: ...], query_states_list[1:]         main_key_states, predict_key_states_list = key_states_list[0], key_states_list[1:]        ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `predict_logits`

Occurrences: 8

Context: ..., self.config.ngram, sequence_length, -1)         predict_logits = self.lm_head(predicting_streams)          logit...

[View in documentation](modeling_prophetnet.py_docs.md)

### `predict_query_states`

Occurrences: 2

Context: ...er_heads, sequence_length, head_dimesion]         predict_query_states = torch.stack(predict_query_states_list, 1).view(...

[View in documentation](modeling_prophetnet.py_docs.md)

### `predict_query_states_list`

Occurrences: 2

Context: ...hidden_states_list[1:]         main_query_states, predict_query_states_list = query_states_list[0], query_states_list[1:]    ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `predict_relative_buckets`

Occurrences: 5

Context: ...vice).repeat(1, 1)         main_relative_buckets, predict_relative_buckets = compute_all_stream_relative_buckets(           ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `predict_relative_pos_embeddings`

Occurrences: 7

Context: ...batch_size, ngram, number_heads, sequence_length, predict_relative_pos_embeddings]         predict_relative_pos_embeddings = self.g...

[View in documentation](modeling_prophetnet.py_docs.md)

### `predict_relative_position_buckets`

Occurrences: 23

Context: ...ative_positions, is_bidirectional=False     )     predict_relative_position_buckets = compute_relative_buckets(         num_buckets, ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `predict_value_states`

Occurrences: 2

Context: ... ngram, 2*sequence_length, head_dimesion]         predict_value_states = torch.cat(             [torch.cat([main_value_s...

[View in documentation](modeling_prophetnet.py_docs.md)

### `predict_value_states_list`

Occurrences: 2

Context: ...], key_states_list[1:]         main_value_states, predict_value_states_list = value_states_list[0], value_states_list[1:]    ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `predicting_stream_pos_embed`

Occurrences: 3

Context: ...e_buffered_relative_buckets(position_ids)         predicting_stream_pos_embed = self.position_embeddings._forward(position_ids ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `predicting_stream_relative_positions`

Occurrences: 6

Context: ...on_ids.unsqueeze(-1)      # predicting stream     predicting_stream_relative_positions = torch.cat((position_ids - 1, position_ids), dim...

[View in documentation](modeling_prophetnet.py_docs.md)

### `predicting_streams`

Occurrences: 4

Context: ...ecoder_inputs_embeds.shape[:2]         )          predicting_streams = outputs[1].view(batch_size, self.config.ngram, ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `prepare_attention_mask`

Occurrences: 2

Context: ...     ]             extended_attention_mask = self.prepare_attention_mask(hidden_states, attention_mask)             extend...

[View in documentation](modeling_prophetnet.py_docs.md)

### `prepare_decoder_input_ids_from_labels`

Occurrences: 1

Context: ...eps_i * smooth_loss          return loss      def prepare_decoder_input_ids_from_labels(self, labels: torch.Tensor):         return self....

[View in documentation](modeling_prophetnet.py_docs.md)

### `prepare_for_onnx_export_`

Occurrences: 1

Context: ...f.head_dim).transpose(1, 2).contiguous()      def prepare_for_onnx_export_(self):         self.onnx_trace = True      def fo...

[View in documentation](modeling_prophetnet.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...eps_i * smooth_loss          return loss      def prepare_inputs_for_generation(         self,         input_ids,         past_ke...

[View in documentation](modeling_prophetnet.py_docs.md)

### `prepare_predict_attention_mask`

Occurrences: 2

Context: ...           extended_predict_attention_mask = self.prepare_predict_attention_mask(hidden_states, attention_mask)          # prepare...

[View in documentation](modeling_prophetnet.py_docs.md)

### `pretrained`

Occurrences: 1

Context: ...phetNetForCausalLM`] can correctly be loaded from pretrained prophetnet     classes.     """      _tied_weight...

[View in documentation](modeling_prophetnet.py_docs.md)

### `prev_num_input_ids`

Occurrences: 2

Context: ...some cases when exporting to ONNX                 prev_num_input_ids = past_key_values.get_seq_length()               ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `proj_shape`

Occurrences: 4

Context: ...self._shape(value_states, -1, batch_size)         proj_shape = (batch_size, self.num_attn_heads, -1, self.head...

[View in documentation](modeling_prophetnet.py_docs.md)

### `query_proj`

Occurrences: 4

Context: ... nn.Linear(hidden_size, hidden_size)         self.query_proj = nn.Linear(hidden_size, hidden_size)          se...

[View in documentation](modeling_prophetnet.py_docs.md)

### `query_states`

Occurrences: 12

Context: ...ecompute key and value if they are static         query_states = self.query_proj(hidden_states) / (self.head_dim...

[View in documentation](modeling_prophetnet.py_docs.md)

### `query_states_list`

Occurrences: 3

Context: ...idden_states.chunk(1 + self.ngram, dim=1)         query_states_list = query_states.chunk(1 + self.ngram, dim=2)      ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `rel_pos_embeddings`

Occurrences: 20

Context: ...sequence_length, num_buckets * num_heads]         rel_pos_embeddings = self.relative_pos_embeddings(hidden_states)    ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `rel_positions_bucket`

Occurrences: 6

Context: ... inv_relative_positions = -relative_positions     rel_positions_bucket = 0      if is_bidirectional:         num_buckets...

[View in documentation](modeling_prophetnet.py_docs.md)

### `relative_max_distance`

Occurrences: 7

Context: ...elf.num_buckets = config.num_buckets         self.relative_max_distance = config.relative_max_distance         self.num_a...

[View in documentation](modeling_prophetnet.py_docs.md)

### `relative_pos_embeddings`

Occurrences: 3

Context: ...)          # rel position embeddings         self.relative_pos_embeddings = nn.Linear(config.hidden_size, self.num_buckets ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `relative_positions`

Occurrences: 10

Context: ...mpute_relative_buckets(num_buckets, max_distance, relative_positions, is_bidirectional=False):     """     This functi...

[View in documentation](modeling_prophetnet.py_docs.md)

### `return_dict`

Occurrences: 33

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Bas...

[View in documentation](modeling_prophetnet.py_docs.md)

### `return_tensors`

Occurrences: 9

Context: ...  >>> inputs = tokenizer("Hello, my dog is cute", return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `right_block`

Occurrences: 3

Context: ..., dtype=dtype) * torch.finfo(dtype).min     )     right_block = left_block.detach().clone()     # create bias  ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `self_attention_cache`

Occurrences: 2

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_prophetnet.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...nit__()         # 1st residual block         self.self_attn = ProphetNetAttention(config, config.num_encoder_...

[View in documentation](modeling_prophetnet.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ... config.num_encoder_attention_heads)         self.self_attn_layer_norm = LayerNorm(config.hidden_size)          # 2nd re...

[View in documentation](modeling_prophetnet.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...st residual block         ngram_attention_output, self_attn_weights, self_attn_weights_ngram = self.self_attn(       ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `self_attn_weights_ngram`

Occurrences: 2

Context: ...       ngram_attention_output, self_attn_weights, self_attn_weights_ngram = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_prophetnet.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ....onnx_trace = False      def _shape(self, tensor, seq_len, batch_size):         return tensor.view(batch_si...

[View in documentation](modeling_prophetnet.py_docs.md)

### `seq_length`

Occurrences: 13

Context: ...on": cache_position}             )          # get seq_length of main stream only         sequence_length = ngr...

[View in documentation](modeling_prophetnet.py_docs.md)

### `sequence_length`

Occurrences: 87

Context: ..., dtype=torch.float32)   def ngram_attention_bias(sequence_length, ngram, device, dtype):     """     This function...

[View in documentation](modeling_prophetnet.py_docs.md)

### `set_decoder`

Occurrences: 1

Context: ...ophetnet.decoder.word_embeddings = value      def set_decoder(self, decoder):         self.prophetnet.decoder =...

[View in documentation](modeling_prophetnet.py_docs.md)

### `set_input_embeddings`

Occurrences: 4

Context: ...lf):         return self.word_embeddings      def set_input_embeddings(self, value):         self.word_embeddings = valu...

[View in documentation](modeling_prophetnet.py_docs.md)

### `shifted_input_ids`

Occurrences: 8

Context: ...   )          # shift inputs to the right         shifted_input_ids = input_ids.new_zeros(input_ids.shape)         sh...

[View in documentation](modeling_prophetnet.py_docs.md)

### `shifting`

Occurrences: 1

Context: ...ds is None:             # get decoder inputs from shifting lm labels to the right             decoder_input_...

[View in documentation](modeling_prophetnet.py_docs.md)

### `smooth_loss`

Occurrences: 12

Context: ...")          if self.config.eps > 0.0:             smooth_loss = -lprobs.sum(dim=-1, keepdim=True)             n...

[View in documentation](modeling_prophetnet.py_docs.md)

### `softmax`

Occurrences: 10

Context: ...fig   logger = logging.get_logger(__name__)   def softmax(hidden_state, dim, onnx_trace=False):     if onnx...

[View in documentation](modeling_prophetnet.py_docs.md)

### `src_len`

Occurrences: 5

Context: ...ttn_heads, self.head_dim).transpose(1, 2)         src_len = key_states.size(2)          attn_weights = torc...

[View in documentation](modeling_prophetnet.py_docs.md)

### `stream_idx`

Occurrences: 4

Context: ..._block.detach().clone()     # create bias     for stream_idx in range(ngram):         right_block[stream_idx]....

[View in documentation](modeling_prophetnet.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...etConfig     base_model_prefix = "prophetnet"     supports_gradient_checkpointing = True      def _shift_right(self, input_ids):   ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `target_sequence_length`

Occurrences: 4

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):             Indices of decoder in...

[View in documentation](modeling_prophetnet.py_docs.md)

### `tgt_len`

Occurrences: 10

Context: ...le[Tensor, Optional[Tensor]]:         batch_size, tgt_len, hidden_size = hidden_states.size()          # if...

[View in documentation](modeling_prophetnet.py_docs.md)

### `tokenizer_dec`

Occurrences: 2

Context: ...ned("google-bert/bert-large-uncased")         >>> tokenizer_dec = AutoTokenizer.from_pretrained("microsoft/prophe...

[View in documentation](modeling_prophetnet.py_docs.md)

### `tokenizer_enc`

Occurrences: 2

Context: ...toTokenizer         >>> import torch          >>> tokenizer_enc = BertTokenizer.from_pretrained("google-bert/bert...

[View in documentation](modeling_prophetnet.py_docs.md)

### `torch`

Occurrences: 166

Context: ...aclass from typing import Optional, Union  import torch from torch import Tensor, nn from torch.nn import...

[View in documentation](modeling_prophetnet.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...n  import torch from torch import Tensor, nn from torch.nn import LayerNorm  from ...activations import ACT2...

[View in documentation](modeling_prophetnet.py_docs.md)

### `transformers`

Occurrences: 10

Context: ... our [kv cache guide](https://huggingface.co/docs/transformers/en/kv_cache).          Contains pre-computed hidd...

[View in documentation](modeling_prophetnet.py_docs.md)

### `type_as`

Occurrences: 3

Context: ...              torch.cumsum(attention_mask, dim=1).type_as(attention_mask) * attention_mask                 ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t warnings from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_prophetnet.py_docs.md)

### `use_cache`

Occurrences: 40

Context: ...t_key_values (`Cache`, *optional*, returned when `use_cache=True` is passed or when `config.use_cache=True`):...

[View in documentation](modeling_prophetnet.py_docs.md)

### `use_return_dict`

Occurrences: 5

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is None and inputs_embeds i...

[View in documentation](modeling_prophetnet.py_docs.md)

### `val_if_large`

Occurrences: 5

Context: ...= torch.lt(inv_relative_positions, max_exact)     val_if_large = max_exact + torch.log(inv_relative_positions.fl...

[View in documentation](modeling_prophetnet.py_docs.md)

### `value_proj`

Occurrences: 4

Context: ... nn.Linear(hidden_size, hidden_size)         self.value_proj = nn.Linear(hidden_size, hidden_size)         sel...

[View in documentation](modeling_prophetnet.py_docs.md)

### `value_states`

Occurrences: 15

Context: ... generated id, we can subsequently re-use all key/value_states from cache                     curr_past_key_valu...

[View in documentation](modeling_prophetnet.py_docs.md)

### `value_states_list`

Occurrences: 3

Context: ...= key_states.chunk(1 + self.ngram, dim=2)         value_states_list = value_states.chunk(1 + self.ngram, dim=2)      ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `vocab_size`

Occurrences: 16

Context: ...ape `(batch_size, decoder_sequence_length, config.vocab_size)`):         Prediction scores of the main stream ...

[View in documentation](modeling_prophetnet.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache=True` is incompa...

[View in documentation](modeling_prophetnet.py_docs.md)

### `warnings`

Occurrences: 3

Context: ...ates version)."""  import copy import math import warnings from dataclasses import dataclass from typing imp...

[View in documentation](modeling_prophetnet.py_docs.md)

### `word_embeddings`

Occurrences: 29

Context: ...):         super().__init__(config)          self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_prophetnet.py_docs.md)

### `zeros_like`

Occurrences: 3

Context: ...         + torch.lt(inv_relative_positions, torch.zeros_like(inv_relative_positions)).int() * num_buckets     ...

[View in documentation](modeling_prophetnet.py_docs.md)

