# Keywords: modeling_bart.py

**File**: `src/transformers/models/bart/modeling_bart.py`
**Keywords extracted**: 278

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...sEntropyLoss, MSELoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_bart.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_bart.py_docs.md)

### `AutoTokenizer`

Occurrences: 12

Context: ...                  Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_bart.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations i...

[View in documentation](modeling_bart.py_docs.md)

### `BartAttention`

Occurrences: 4

Context: ...s()      return attn_output, attn_weights   class BartAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_bart.py_docs.md)

### `BartClassificationHead`

Occurrences: 2

Context: ...oss_attn_weights)          return outputs   class BartClassificationHead(nn.Module):     """Head for sentence-level classi...

[View in documentation](modeling_bart.py_docs.md)

### `BartConfig`

Occurrences: 12

Context: ...g,     logging, ) from .configuration_bart import BartConfig   logger = logging.get_logger(__name__)   def shi...

[View in documentation](modeling_bart.py_docs.md)

### `BartDecoder`

Occurrences: 3

Context: ...ates, attentions=all_attentions         )   class BartDecoder(BartPreTrainedModel):     """     Transformer dec...

[View in documentation](modeling_bart.py_docs.md)

### `BartDecoderLayer`

Occurrences: 4

Context: ...= (attn_weights,)          return outputs   class BartDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_bart.py_docs.md)

### `BartDecoderWrapper`

Occurrences: 2

Context: ...ons=outputs.encoder_attentions,         )   class BartDecoderWrapper(BartPreTrainedModel):     """     This wrapper cl...

[View in documentation](modeling_bart.py_docs.md)

### `BartEncoder`

Occurrences: 2

Context: ...d.",             FutureWarning,         )   class BartEncoder(BartPreTrainedModel):     """     Transformer enc...

[View in documentation](modeling_bart.py_docs.md)

### `BartEncoderLayer`

Occurrences: 4

Context: ...         return attn_output, attn_weights   class BartEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_bart.py_docs.md)

### `BartForCausalLM`

Occurrences: 4

Context: ...ts tied to the input embeddings).     """ ) class BartForCausalLM(BartPreTrainedModel, GenerationMixin):     _tied_...

[View in documentation](modeling_bart.py_docs.md)

### `BartForConditionalGeneration`

Occurrences: 6

Context: ...d. Can be used for summarization.     """ ) class BartForConditionalGeneration(BartPreTrainedModel, GenerationMixin):     base_m...

[View in documentation](modeling_bart.py_docs.md)

### `BartForQuestionAnswering`

Occurrences: 2

Context: ...der_attentions,         )   @auto_docstring class BartForQuestionAnswering(BartPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_bart.py_docs.md)

### `BartForSequenceClassification`

Occurrences: 2

Context: ... output) e.g. for GLUE     tasks.     """ ) class BartForSequenceClassification(BartPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_bart.py_docs.md)

### `BartLearnedPositionalEmbedding`

Occurrences: 3

Context: ...d_token_id)      return shifted_input_ids   class BartLearnedPositionalEmbedding(nn.Embedding):     """     This module learns pos...

[View in documentation](modeling_bart.py_docs.md)

### `BartModel`

Occurrences: 5

Context: ...oss_attentions,         )   @auto_docstring class BartModel(BartPreTrainedModel):     _tied_weights_keys = { ...

[View in documentation](modeling_bart.py_docs.md)

### `BartPreTrainedModel`

Occurrences: 14

Context: ...     return hidden_states   @auto_docstring class BartPreTrainedModel(PreTrainedModel):     config: BartConfig     base...

[View in documentation](modeling_bart.py_docs.md)

### `BartPretrainedModel`

Occurrences: 2

Context: ...d.",             FutureWarning,         )   class BartPretrainedModel(BartPreTrainedModel):     def __init_subclass__(s...

[View in documentation](modeling_bart.py_docs.md)

### `BartScaledWordEmbedding`

Occurrences: 4

Context: ...per().forward(position_ids + self.offset)   class BartScaledWordEmbedding(nn.Embedding):     """     This module overrides ...

[View in documentation](modeling_bart.py_docs.md)

### `BaseModelOutput`

Occurrences: 6

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modeling_bart.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Seq2S...

[View in documentation](modeling_bart.py_docs.md)

### `Cache`

Occurrences: 10

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_bart.py_docs.md)

### `Callable`

Occurrences: 2

Context: ... math import warnings from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_bart.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 5

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations import ACT2FN from ...

[View in documentation](modeling_bart.py_docs.md)

### `DynamicCache`

Occurrences: 4

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_bart.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 5

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_bart.py_docs.md)

### `EncoderDecoderModel`

Occurrences: 1

Context: ...guage model is     used in combination with the [`EncoderDecoderModel`] framework.     """      def __init__(self, conf...

[View in documentation](modeling_bart.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_bart.py_docs.md)

### `FloatTensor`

Occurrences: 34

Context: ...rward(         self,         hidden_states: torch.FloatTensor,         attention_mask: torch.FloatTensor,      ...

[View in documentation](modeling_bart.py_docs.md)

### `FutureWarning`

Occurrences: 2

Context: ... use `BartPreTrainedModel` instead.",             FutureWarning,         )   class BartPretrainedModel(BartPreTra...

[View in documentation](modeling_bart.py_docs.md)

### `GenerationMixin`

Occurrences: 3

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...masking_utils import create_bidirectional...

[View in documentation](modeling_bart.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_bart.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2021 The Fairseq Authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_bart.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...coder_states + (hidden_states,)             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_bart.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropout = config.dro...

[View in documentation](modeling_bart.py_docs.md)

### `LongTensor`

Occurrences: 42

Context: ...r more detail.             cache_position (`torch.LongTensor` of shape `(sequence_length)`, *optional*):      ...

[View in documentation](modeling_bart.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...              Whether or not to return a [`~utils.ModelOutput`] instead of a plain tuple.         """         o...

[View in documentation](modeling_bart.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...    embed_dim,         )         self.layers = nn.ModuleList([BartEncoderLayer(config, layer_idx=i) for i in r...

[View in documentation](modeling_bart.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ... and inputs_embeds is not None:             raise NotImplementedError(                 f"Passing input embeddings is cu...

[View in documentation](modeling_bart.py_docs.md)

### `Optional`

Occurrences: 109

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_bart.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_bart.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 12

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and                 [`PreTrainedTokenize...

[View in documentation](modeling_bart.py_docs.md)

### `PretrainedBartModel`

Occurrences: 4

Context: ...ds,         }         return dummy_inputs   class PretrainedBartModel(BartPreTrainedModel):     def __init_subclass__(s...

[View in documentation](modeling_bart.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch BART model."""  import math import warnings from ...

[View in documentation](modeling_bart.py_docs.md)

### `TransformersKwargs`

Occurrences: 2

Context: ...ng_utils import Unpack from ...utils import (     TransformersKwargs,     auto_docstring,     is_torchdynamo_compiling...

[View in documentation](modeling_bart.py_docs.md)

### `Unpack`

Occurrences: 3

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import (     TransformersKwargs,   ...

[View in documentation](modeling_bart.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...en_id      if pad_token_id is None:         raise ValueError("self.model.config.pad_token_id has to be defined...

[View in documentation](modeling_bart.py_docs.md)

### `__init__`

Occurrences: 28

Context: ...ings up to a fixed maximum size.     """      def __init__(self, num_embeddings: int, embedding_dim: int):  ...

[View in documentation](modeling_bart.py_docs.md)

### `__init_subclass__`

Occurrences: 2

Context: ...PretrainedBartModel(BartPreTrainedModel):     def __init_subclass__(self):         warnings.warn(             "The cl...

[View in documentation](modeling_bart.py_docs.md)

### `_resize_final_logits_bias`

Occurrences: 2

Context: ..., pad_to_multiple_of, mean_resizing)         self._resize_final_logits_bias(new_embeddings.weight.shape[0])         return ne...

[View in documentation](modeling_bart.py_docs.md)

### `activation_dropout`

Occurrences: 6

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout         self.fc1 = nn...

[View in documentation](modeling_bart.py_docs.md)

### `activation_fn`

Occurrences: 4

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_bart.py_docs.md)

### `activation_function`

Occurrences: 2

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_bart.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ...ForCausalLM.from_pretrained("facebook/bart-base", add_cross_attention=False)         >>> assert model.config.is_decoder...

[View in documentation](modeling_bart.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_bart.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modeling_bart.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...=self.training)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_bart.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_bart.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...coder_attention_heads,             dropout=config.attention_dropout,             config=config,             layer_idx...

[View in documentation](modeling_bart.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...values.is_updated[self.layer_idx] = True          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_bart.py_docs.md)

### `attention_mask`

Occurrences: 49

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_bart.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_bart.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_bart.py_docs.md)

### `auto_docstring`

Occurrences: 12

Context: ...rom ...utils import (     TransformersKwargs,     auto_docstring,     is_torchdynamo_compiling,     logging, ) fro...

[View in documentation](modeling_bart.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...odel(PreTrainedModel):     config: BartConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_bart.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...in_length=0, max_length=20)         >>> tokenizer.batch_decode(summary_ids, skip_special_tokens=True, clean_up_t...

[View in documentation](modeling_bart.py_docs.md)

### `batch_size`

Occurrences: 23

Context: ...         input_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):                 Indices of i...

[View in documentation](modeling_bart.py_docs.md)

### `cache`

Occurrences: 6

Context: ...can subsequently re-use all key/value_states from cache                     curr_past_key_values = past_k...

[View in documentation](modeling_bart.py_docs.md)

### `cache_position`

Occurrences: 35

Context: ...         output_attentions: bool = False,         cache_position: Optional[torch.Tensor] = None,         # TODO: w...

[View in documentation](modeling_bart.py_docs.md)

### `cache_utils`

Occurrences: 2

Context: ...SELoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_bart.py_docs.md)

### `clamp_value`

Occurrences: 3

Context: ...isnan(hidden_states).any()         ):             clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_bart.py_docs.md)

### `classification_head`

Occurrences: 2

Context: ...      self.model = BartModel(config)         self.classification_head = BartClassificationHead(             config.d_mo...

[View in documentation](modeling_bart.py_docs.md)

### `classifier_dropout`

Occurrences: 1

Context: ...            config.num_labels,             config.classifier_dropout,         )          # Initialize weights and appl...

[View in documentation](modeling_bart.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...tch_decode(summary_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]         'PG&E scheduled the blackouts i...

[View in documentation](modeling_bart.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... BART model."""  import math import warnings from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_bart.py_docs.md)

### `configuration_bart`

Occurrences: 1

Context: ...   is_torchdynamo_compiling,     logging, ) from .configuration_bart import BartConfig   logger = logging.get_logger(_...

[View in documentation](modeling_bart.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 3

Context: ...port GenerationMixin from ...masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_flash_attent...

[View in documentation](modeling_bart.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: .....masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_bart.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_bart.py_docs.md)

### `cross_attentions`

Occurrences: 12

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_states = curr_past_key_values.lay...

[View in documentation](modeling_bart.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ..._states)          # Cross-Attention Block         cross_attn_weights = None         if encoder_hidden_states is not No...

[View in documentation](modeling_bart.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...l key/value_states from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_bart.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_bart.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     The BART Model with a language modeling h...

[View in documentation](modeling_bart.py_docs.md)

### `d_model`

Occurrences: 12

Context: ...uper().__init__()         self.embed_dim = config.d_model          self.self_attn = BartAttention(         ...

[View in documentation](modeling_bart.py_docs.md)

### `dec_attn`

Occurrences: 2

Context: ...ts of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(         ...

[View in documentation](modeling_bart.py_docs.md)

### `dec_features`

Occurrences: 2

Context: ...        )          # decoder outputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         d...

[View in documentation](modeling_bart.py_docs.md)

### `dec_hidden`

Occurrences: 2

Context: ...tputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder...

[View in documentation](modeling_bart.py_docs.md)

### `decoder_attention_heads`

Occurrences: 2

Context: ..._dim=self.embed_dim,             num_heads=config.decoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_bart.py_docs.md)

### `decoder_attention_mask`

Occurrences: 15

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.LongTensor] = None,         encod...

[View in documentation](modeling_bart.py_docs.md)

### `decoder_attentions`

Occurrences: 7

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_bart.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.decoder_ffn_dim)         self.fc2 = nn.Linear(config.decoder_ffn_...

[View in documentation](modeling_bart.py_docs.md)

### `decoder_hidden_states`

Occurrences: 7

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modeling_bart.py_docs.md)

### `decoder_input_ids`

Occurrences: 47

Context: ...sed, the user can optionally input only the last `decoder_input_ids` (those                 that don't have their pas...

[View in documentation](modeling_bart.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 17

Context: ...or("You cannot specify both decoder_input_ids and decoder_inputs_embeds at the same time")         elif input_ids is not ...

[View in documentation](modeling_bart.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states is not None) else None          for idx, decoder_layer in enumerate(self.layers):             # add Laye...

[View in documentation](modeling_bart.py_docs.md)

### `decoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.decoder_layerdrop         self.padding_idx = config.pad_token_id   ...

[View in documentation](modeling_bart.py_docs.md)

### `decoder_layers`

Occurrences: 2

Context: ..."""     Transformer decoder consisting of *config.decoder_layers* layers. Each layer is a [`BartDecoderLayer`]    ...

[View in documentation](modeling_bart.py_docs.md)

### `decoder_outputs`

Occurrences: 7

Context: ...s, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modeling_bart.py_docs.md)

### `decoder_start_token_id`

Occurrences: 5

Context: ...right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     Shift input ids one token to t...

[View in documentation](modeling_bart.py_docs.md)

### `dropout_probability`

Occurrences: 4

Context: ...lse             if self.training:                 dropout_probability = torch.rand([])                 if dropout_proba...

[View in documentation](modeling_bart.py_docs.md)

### `dummy_inputs`

Occurrences: 3

Context: ...n_compile_fullgraph = True      @property     def dummy_inputs(self):         pad_token = self.config.pad_token_...

[View in documentation](modeling_bart.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_bart.py_docs.md)

### `embed_dim`

Occurrences: 40

Context: ...paper"""      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: fl...

[View in documentation](modeling_bart.py_docs.md)

### `embed_pos`

Occurrences: 4

Context: ...ts_embeds = self.embed_tokens(input_ids)          embed_pos = self.embed_positions(input)         embed_pos =...

[View in documentation](modeling_bart.py_docs.md)

### `embed_positions`

Occurrences: 4

Context: ..., embed_scale=embed_scale         )          self.embed_positions = BartLearnedPositionalEmbedding(             con...

[View in documentation](modeling_bart.py_docs.md)

### `embed_scale`

Occurrences: 13

Context: ...dings: int, embedding_dim: int, padding_idx: int, embed_scale: Optional[float] = 1.0):         super().__init__...

[View in documentation](modeling_bart.py_docs.md)

### `embed_tokens`

Occurrences: 13

Context: ...`].      Args:         config: BartConfig         embed_tokens (nn.Embedding): output embedding     """      def...

[View in documentation](modeling_bart.py_docs.md)

### `embedding_dim`

Occurrences: 4

Context: ... """      def __init__(self, num_embeddings: int, embedding_dim: int):         # Bart is set up so that if paddin...

[View in documentation](modeling_bart.py_docs.md)

### `encoder_attention_heads`

Occurrences: 1

Context: ..._dim=self.embed_dim,             num_heads=config.encoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_bart.py_docs.md)

### `encoder_attention_mask`

Occurrences: 13

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_bart.py_docs.md)

### `encoder_attentions`

Occurrences: 7

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )   @auto_doc...

[View in documentation](modeling_bart.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ..._norm = nn.LayerNorm(self.embed_dim)         self.encoder_attn = BartAttention(             self.embed_dim,     ...

[View in documentation](modeling_bart.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...      layer_idx=layer_idx,         )         self.encoder_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.fc1 =...

[View in documentation](modeling_bart.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.encoder_ffn_dim)         self.fc2 = nn.Linear(config.encoder_ffn_...

[View in documentation](modeling_bart.py_docs.md)

### `encoder_hidden_states`

Occurrences: 23

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modeling_bart.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 7

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_bart.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ... if output_attentions else None          for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_bart.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.encoder_layerdrop          embed_dim = config.d_model         self....

[View in documentation](modeling_bart.py_docs.md)

### `encoder_layers`

Occurrences: 2

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* self attention layers. Each layer is a     [`Bar...

[View in documentation](modeling_bart.py_docs.md)

### `encoder_outputs`

Occurrences: 25

Context: ..._mask: Optional[torch.LongTensor] = None,         encoder_outputs: Optional[list[torch.FloatTensor]] = None,       ...

[View in documentation](modeling_bart.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):                 Sequ...

[View in documentation](modeling_bart.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ...attention_mask=attention_mask,         )          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_bart.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_bart.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_bart.py_docs.md)

### `end_positions`

Occurrences: 9

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         input...

[View in documentation](modeling_bart.py_docs.md)

### `eos_mask`

Occurrences: 3

Context: ...states = outputs[0]  # last hidden state          eos_mask = input_ids.eq(self.config.eos_token_id).to(hidde...

[View in documentation](modeling_bart.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...ry#decoder-input-ids)              Bart uses the `eos_token_id` as the starting token for `decoder_input_ids` ge...

[View in documentation](modeling_bart.py_docs.md)

### `expected_shape`

Occurrences: 2

Context: ...          >>> logits = outputs.logits         >>> expected_shape = [1, inputs.input_ids.shape[-1], model.config.vo...

[View in documentation](modeling_bart.py_docs.md)

### `extra_bias`

Occurrences: 2

Context: ...ias[:, :new_num_tokens]         else:             extra_bias = torch.zeros((1, new_num_tokens - old_num_tokens...

[View in documentation](modeling_bart.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...fig.encoder_ffn_dim, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim)      def forward( ...

[View in documentation](modeling_bart.py_docs.md)

### `final_logits_bias`

Occurrences: 8

Context: ...t",     }     _keys_to_ignore_on_load_missing = ["final_logits_bias"]      def __init__(self, config: BartConfig):   ...

[View in documentation](modeling_bart.py_docs.md)

### `forward`

Occurrences: 18

Context: ...embeddings + self.offset, embedding_dim)      def forward(         self, input_ids: torch.Tensor, past_key_...

[View in documentation](modeling_bart.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...         >>> model = BartForConditionalGeneration.from_pretrained("facebook/bart-large-cnn")         >>> tokenizer ...

[View in documentation](modeling_bart.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...         return self.model.get_encoder()      def get_decoder(self):         return self.model.get_decoder()   ...

[View in documentation](modeling_bart.py_docs.md)

### `get_encoder`

Occurrences: 3

Context: ... self.decoder.embed_tokens = self.shared      def get_encoder(self):         return self.encoder      @auto_doc...

[View in documentation](modeling_bart.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.shared      def set_in...

[View in documentation](modeling_bart.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_bart import BartConfig   logger = logging.get_logger(__name__)   def shift_tokens_right(input_ids: tor...

[View in documentation](modeling_bart.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modeling_bart.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...embedding = nn.LayerNorm(embed_dim)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_bart.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         self.config = co...

[View in documentation](modeling_bart.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`, *optional*):                 Optionally, inste...

[View in documentation](modeling_bart.py_docs.md)

### `hidden_states`

Occurrences: 122

Context: ...ias=bias)      def forward(         self,         hidden_states: torch.Tensor,         key_value_states: Optional...

[View in documentation](modeling_bart.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_bart.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_bart.py_docs.md)

### `inner_dim`

Occurrences: 3

Context: ...__(         self,         input_dim: int,         inner_dim: int,         num_classes: int,         pooler_dr...

[View in documentation](modeling_bart.py_docs.md)

### `input_dim`

Occurrences: 2

Context: ...asks."""      def __init__(         self,         input_dim: int,         inner_dim: int,         num_classes...

[View in documentation](modeling_bart.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_bart.py_docs.md)

### `input_ids`

Occurrences: 70

Context: ...ing.get_logger(__name__)   def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_t...

[View in documentation](modeling_bart.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...t None:             input = input_ids             input_shape = input.shape             input_ids = input_ids.v...

[View in documentation](modeling_bart.py_docs.md)

### `inputs_embeds`

Occurrences: 46

Context: ...tion_mask: Optional[torch.Tensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modeling_bart.py_docs.md)

### `is_causal`

Occurrences: 4

Context: ... bool = False,         bias: bool = True,         is_causal: bool = False,         config: Optional[BartConfi...

[View in documentation](modeling_bart.py_docs.md)

### `is_cross_attention`

Occurrences: 7

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None          # determi...

[View in documentation](modeling_bart.py_docs.md)

### `is_decoder`

Occurrences: 8

Context: ...heads: int,         dropout: float = 0.0,         is_decoder: bool = False,         bias: bool = True,        ...

[View in documentation](modeling_bart.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ... encoder_hidden_states is not None or self.config.is_encoder_decoder                 else DynamicCache(config=self.con...

[View in documentation](modeling_bart.py_docs.md)

### `is_torchdynamo_compiling`

Occurrences: 2

Context: ...(     TransformersKwargs,     auto_docstring,     is_torchdynamo_compiling,     logging, ) from .configuration_bart import B...

[View in documentation](modeling_bart.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...es).view(*q_input_shape).transpose(1, 2)          is_updated = False         if past_key_values is not None:  ...

[View in documentation](modeling_bart.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...creating this class."             )          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_bart.py_docs.md)

### `key_states`

Occurrences: 7

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_bart.py_docs.md)

### `key_value_states`

Occurrences: 6

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_bart.py_docs.md)

### `kv_cache`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).                  Contains pre-computed hidden-s...

[View in documentation](modeling_bart.py_docs.md)

### `kv_input_shape`

Occurrences: 3

Context: ...shape = (bsz, tgt_len, -1, self.head_dim)         kv_input_shape = (bsz, src_len, -1, self.head_dim)          # ge...

[View in documentation](modeling_bart.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=encoder_states, atte...

[View in documentation](modeling_bart.py_docs.md)

### `layer_idx`

Occurrences: 21

Context: ...     config: Optional[BartConfig] = None,         layer_idx: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_bart.py_docs.md)

### `layer_outputs`

Occurrences: 8

Context: ...p = True              if to_drop:                 layer_outputs = (None, None)             else:                 ...

[View in documentation](modeling_bart.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.mod...

[View in documentation](modeling_bart.py_docs.md)

### `layernorm_embedding`

Occurrences: 4

Context: ... i in range(config.encoder_layers)])         self.layernorm_embedding = nn.LayerNorm(embed_dim)          self.gradient_...

[View in documentation](modeling_bart.py_docs.md)

### `lm_head`

Occurrences: 6

Context: ...fix = "model"     _tied_weights_keys = {         "lm_head.weight": "model.shared.weight",     }     _keys_t...

[View in documentation](modeling_bart.py_docs.md)

### `lm_logits`

Occurrences: 8

Context: ...cache_position=cache_position,         )          lm_logits = self.lm_head(outputs[0])         lm_logits = lm...

[View in documentation](modeling_bart.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...ition: Optional[torch.LongTensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,     ) -> Union[tup...

[View in documentation](modeling_bart.py_docs.md)

### `loss_fct`

Occurrences: 14

Context: ... labels = labels.to(lm_logits.device)             loss_fct = CrossEntropyLoss()             masked_lm_loss =...

[View in documentation](modeling_bart.py_docs.md)

### `mask_seq_length`

Occurrences: 2

Context: ...e calculated via length of past cache             mask_seq_length = past_key_values_length + seq_length            ...

[View in documentation](modeling_bart.py_docs.md)

### `mask_token_id`

Occurrences: 1

Context: ...    >>> masked_index = (input_ids[0] == tokenizer.mask_token_id).nonzero().item()         >>> probs = logits[0, m...

[View in documentation](modeling_bart.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...in labels by `pad_token_id`     shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)      ret...

[View in documentation](modeling_bart.py_docs.md)

### `masked_index`

Occurrences: 2

Context: ...>>> logits = model(input_ids).logits          >>> masked_index = (input_ids[0] == tokenizer.mask_token_id).nonze...

[View in documentation](modeling_bart.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...f.final_logits_bias.to(lm_logits.device)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_bart.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_bidirectional_mask, create_causal_m...

[View in documentation](modeling_bart.py_docs.md)

### `math`

Occurrences: 4

Context: ...er the License. """PyTorch BART model."""  import math import warnings from collections.abc import Calla...

[View in documentation](modeling_bart.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...   >>> inputs = tokenizer([ARTICLE_TO_SUMMARIZE], max_length=1024, return_tensors="pt")          >>> # Generat...

[View in documentation](modeling_bart.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ken_id         self.max_source_positions = config.max_position_embeddings         embed_scale = math.sqrt(embed_dim) if con...

[View in documentation](modeling_bart.py_docs.md)

### `max_source_positions`

Occurrences: 1

Context: ...lf.padding_idx = config.pad_token_id         self.max_source_positions = config.max_position_embeddings         embed_sc...

[View in documentation](modeling_bart.py_docs.md)

### `max_target_positions`

Occurrences: 1

Context: ...lf.padding_idx = config.pad_token_id         self.max_target_positions = config.max_position_embeddings         embed_sc...

[View in documentation](modeling_bart.py_docs.md)

### `mean_resizing`

Occurrences: 2

Context: ...s: int, pad_to_multiple_of: Optional[int] = None, mean_resizing: bool = True     ) -> nn.Embedding:         new_e...

[View in documentation](modeling_bart.py_docs.md)

### `min_length`

Occurrences: 1

Context: ... model.generate(inputs["input_ids"], num_beams=2, min_length=0, max_length=20)         >>> tokenizer.batch_dec...

[View in documentation](modeling_bart.py_docs.md)

### `modeling_bart`

Occurrences: 4

Context: ...ant to change padding behavior, you should read [`modeling_bart._prepare_decoder_attention_mask`]             and...

[View in documentation](modeling_bart.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...ed_scale   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_bart.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...te_bidirectional_mask, create_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_bart.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_bart.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_bart.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...t,     Seq2SeqSequenceClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_bart.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_bart.py_docs.md)

### `new_bias`

Occurrences: 3

Context: ... if new_num_tokens <= old_num_tokens:             new_bias = self.final_logits_bias[:, :new_num_tokens]     ...

[View in documentation](modeling_bart.py_docs.md)

### `new_embeddings`

Occurrences: 3

Context: ...izing: bool = True     ) -> nn.Embedding:         new_embeddings = super().resize_token_embeddings(new_num_tokens,...

[View in documentation](modeling_bart.py_docs.md)

### `new_num_tokens`

Occurrences: 6

Context: ...)      def resize_token_embeddings(         self, new_num_tokens: int, pad_to_multiple_of: Optional[int] = None, m...

[View in documentation](modeling_bart.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ... right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifted_input_ids[:, 1:] = i...

[View in documentation](modeling_bart.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...summary_ids = model.generate(inputs["input_ids"], num_beams=2, min_length=0, max_length=20)         >>> token...

[View in documentation](modeling_bart.py_docs.md)

### `num_classes`

Occurrences: 2

Context: ...  input_dim: int,         inner_dim: int,         num_classes: int,         pooler_dropout: float,     ):      ...

[View in documentation](modeling_bart.py_docs.md)

### `num_embeddings`

Occurrences: 7

Context: ...xed maximum size.     """      def __init__(self, num_embeddings: int, embedding_dim: int):         # Bart is set ...

[View in documentation](modeling_bart.py_docs.md)

### `num_heads`

Occurrences: 10

Context: ...__(         self,         embed_dim: int,         num_heads: int,         dropout: float = 0.0,         is_de...

[View in documentation](modeling_bart.py_docs.md)

### `num_labels`

Occurrences: 11

Context: ...l,             config.d_model,             config.num_labels,             config.classifier_dropout,         )...

[View in documentation](modeling_bart.py_docs.md)

### `old_num_tokens`

Occurrences: 3

Context: ..._bias(self, new_num_tokens: int) -> None:         old_num_tokens = self.final_logits_bias.shape[-1]         if new...

[View in documentation](modeling_bart.py_docs.md)

### `out_proj`

Occurrences: 4

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_bart.py_docs.md)

### `output_attentions`

Occurrences: 61

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: bool = False,         cache_position: Optional[t...

[View in documentation](modeling_bart.py_docs.md)

### `output_hidden_states`

Occurrences: 43

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_bart.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 2

Context: ...en_embeddings(         self, new_num_tokens: int, pad_to_multiple_of: Optional[int] = None, mean_resizing: bool = True...

[View in documentation](modeling_bart.py_docs.md)

### `pad_token`

Occurrences: 3

Context: ...    @property     def dummy_inputs(self):         pad_token = self.config.pad_token_id         input_ids = to...

[View in documentation](modeling_bart.py_docs.md)

### `pad_token_id`

Occurrences: 12

Context: ...  def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     S...

[View in documentation](modeling_bart.py_docs.md)

### `padding_idx`

Occurrences: 9

Context: ...ng_dim: int):         # Bart is set up so that if padding_idx is specified then offset the embedding ids by 2  ...

[View in documentation](modeling_bart.py_docs.md)

### `past_key_values`

Occurrences: 64

Context: ...ue_states: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_bart.py_docs.md)

### `past_key_values_length`

Occurrences: 8

Context: ...f forward(         self, input_ids: torch.Tensor, past_key_values_length: int = 0, position_ids: Optional[torch.Tensor] = ...

[View in documentation](modeling_bart.py_docs.md)

### `pooler_dropout`

Occurrences: 2

Context: ...inner_dim: int,         num_classes: int,         pooler_dropout: float,     ):         super().__init__()        ...

[View in documentation](modeling_bart.py_docs.md)

### `position_ids`

Occurrences: 7

Context: ...s: torch.Tensor, past_key_values_length: int = 0, position_ids: Optional[torch.Tensor] = None     ):         """...

[View in documentation](modeling_bart.py_docs.md)

### `post_init`

Occurrences: 7

Context: ...e weights and apply final processing         self.post_init()      def forward(         self,         input_i...

[View in documentation](modeling_bart.py_docs.md)

### `prepare_decoder_input_ids_from_labels`

Occurrences: 1

Context: ...ns=outputs.encoder_attentions,         )      def prepare_decoder_input_ids_from_labels(self, labels: torch.Tensor):         return shift...

[View in documentation](modeling_bart.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...bels.to(logits.device)             if self.config.problem_type is None:                 if self.config.num_label...

[View in documentation](modeling_bart.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import (     Transfor...

[View in documentation](modeling_bart.py_docs.md)

### `q_input_shape`

Occurrences: 2

Context: ...pe[1] if is_cross_attention else tgt_len          q_input_shape = (bsz, tgt_len, -1, self.head_dim)         kv_in...

[View in documentation](modeling_bart.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_bart.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...      self.model = BartModel(config)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_bart.py_docs.md)

### `query_states`

Occurrences: 2

Context: ... self.head_dim)          # get query proj         query_states = self.q_proj(hidden_states).view(*q_input_shape)...

[View in documentation](modeling_bart.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...      self.model = BartModel(config)         self.register_buffer("final_logits_bias", torch.zeros((1, self.model.s...

[View in documentation](modeling_bart.py_docs.md)

### `resize_token_embeddings`

Occurrences: 2

Context: ...         return self.model.get_decoder()      def resize_token_embeddings(         self, new_num_tokens: int, pad_to_multip...

[View in documentation](modeling_bart.py_docs.md)

### `return_dict`

Occurrences: 51

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Bas...

[View in documentation](modeling_bart.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...okenizer([ARTICLE_TO_SUMMARIZE], max_length=1024, return_tensors="pt")          >>> # Generate Summary         >>>...

[View in documentation](modeling_bart.py_docs.md)

### `scale_embedding`

Occurrences: 3

Context: ...     embed_scale = math.sqrt(embed_dim) if config.scale_embedding else 1.0          self.embed_tokens = BartScaledW...

[View in documentation](modeling_bart.py_docs.md)

### `self_attention_cache`

Occurrences: 2

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_bart.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...    self.embed_dim = config.d_model          self.self_attn = BartAttention(             embed_dim=self.embed...

[View in documentation](modeling_bart.py_docs.md)

### `self_attn_cache`

Occurrences: 2

Context: ...seq_length, device=inputs_embeds.device)          self_attn_cache = (             past_key_values.self_attention_ca...

[View in documentation](modeling_bart.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...      layer_idx=layer_idx,         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropo...

[View in documentation](modeling_bart.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_bart.py_docs.md)

### `sentence_representation`

Occurrences: 2

Context: ...t have the same number of <eos> tokens.")         sentence_representation = hidden_states[eos_mask, :].view(hidden_states.s...

[View in documentation](modeling_bart.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...        if position_ids is None:             bsz, seq_len = input_ids.shape[:2]             position_ids = ...

[View in documentation](modeling_bart.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...g=self.config)             )          batch_size, seq_length = inputs_embeds.size()[:-1]         past_key_valu...

[View in documentation](modeling_bart.py_docs.md)

### `sequence_length`

Occurrences: 11

Context: ...    cache_position (`torch.LongTensor` of shape `(sequence_length)`, *optional*):                 Indices depicting...

[View in documentation](modeling_bart.py_docs.md)

### `sequence_output`

Occurrences: 2

Context: ...cache_position=cache_position,         )          sequence_output = outputs[0]          logits = self.qa_outputs(se...

[View in documentation](modeling_bart.py_docs.md)

### `set_decoder`

Occurrences: 1

Context: ... self.model.decoder.embed_tokens = value      def set_decoder(self, decoder):         self.model.decoder = deco...

[View in documentation](modeling_bart.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ...ddings(self):         return self.shared      def set_input_embeddings(self, value):         self.shared = value        ...

[View in documentation](modeling_bart.py_docs.md)

### `shift_tokens_right`

Occurrences: 4

Context: ...fig   logger = logging.get_logger(__name__)   def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decod...

[View in documentation](modeling_bart.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ...ift input ids one token to the right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifte...

[View in documentation](modeling_bart.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_bart.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...)         >>> tokenizer.batch_decode(summary_ids, skip_special_tokens=True, clean_up_tokenization_spaces=False)[0]     ...

[View in documentation](modeling_bart.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...]         # Only compute necessary logits         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_bart.py_docs.md)

### `src_len`

Occurrences: 5

Context: ...  bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_value_states.shape[1] if is_cross_attention...

[View in documentation](modeling_bart.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_bart.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_bart.py_docs.md)

### `start_positions`

Occurrences: 9

Context: ...Optional[list[torch.FloatTensor]] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_bart.py_docs.md)

### `summary_ids`

Occurrences: 2

Context: ..."pt")          >>> # Generate Summary         >>> summary_ids = model.generate(inputs["input_ids"], num_beams=2...

[View in documentation](modeling_bart.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...g: BartConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True     _keys_to_ignore_on_load_unexpected = [...

[View in documentation](modeling_bart.py_docs.md)

### `target_sequence_length`

Occurrences: 8

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):             Indices of decoder in...

[View in documentation](modeling_bart.py_docs.md)

### `tgt_len`

Occurrences: 7

Context: ...ne          # determine input shapes         bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_...

[View in documentation](modeling_bart.py_docs.md)

### `to_drop`

Occurrences: 3

Context: ...co/papers/1909.11556 for description)             to_drop = False             if self.training:            ...

[View in documentation](modeling_bart.py_docs.md)

### `torch`

Occurrences: 134

Context: ...llable from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_bart.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_bart.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_bart.py_docs.md)

### `transformers`

Occurrences: 5

Context: ...ard(input_ids) * self.embed_scale   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward...

[View in documentation](modeling_bart.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...ard(input_ids) * self.embed_scale   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_bart.py_docs.md)

### `typing`

Occurrences: 1

Context: ...arnings from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_bart.py_docs.md)

### `unique_consecutive`

Occurrences: 1

Context: ...d).to(hidden_states.device)          if len(torch.unique_consecutive(eos_mask.sum(1))) > 1:             raise ValueErr...

[View in documentation](modeling_bart.py_docs.md)

### `use_cache`

Occurrences: 39

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = True,         cache_position: O...

[View in documentation](modeling_bart.py_docs.md)

### `use_return_dict`

Occurrences: 7

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # retrieve input_ids and inputs_embeds  ...

[View in documentation](modeling_bart.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_bart.py_docs.md)

### `value_states`

Occurrences: 9

Context: ... generated id, we can subsequently re-use all key/value_states from cache                     curr_past_key_valu...

[View in documentation](modeling_bart.py_docs.md)

### `vocab_size`

Occurrences: 13

Context: ...ens = BartScaledWordEmbedding(             config.vocab_size, embed_dim, self.padding_idx, embed_scale=embed_s...

[View in documentation](modeling_bart.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...x is None and self.is_decoder:             logger.warning_once(                 f"Instantiating a decoder {self....

[View in documentation](modeling_bart.py_docs.md)

### `warnings`

Occurrences: 3

Context: ...se. """PyTorch BART model."""  import math import warnings from collections.abc import Callable from typing ...

[View in documentation](modeling_bart.py_docs.md)

