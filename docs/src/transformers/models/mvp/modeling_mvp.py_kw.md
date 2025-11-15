# Keywords: modeling_mvp.py

**File**: `src/transformers/models/mvp/modeling_mvp.py`
**Keywords extracted**: 280

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...sEntropyLoss, MSELoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_mvp.py_docs.md)

### `AutoTokenizer`

Occurrences: 14

Context: ...                  Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_mvp.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations i...

[View in documentation](modeling_mvp.py_docs.md)

### `BartClassificationHead`

Occurrences: 1

Context: ...opied from transformers.models.bart.modeling_bart.BartClassificationHead with Bart->MVP class MvpClassificationHead(nn.Mod...

[View in documentation](modeling_mvp.py_docs.md)

### `BartDecoderWrapper`

Occurrences: 1

Context: ...opied from transformers.models.bart.modeling_bart.BartDecoderWrapper with Bart->Mvp class MvpDecoderWrapper(MvpPreTrai...

[View in documentation](modeling_mvp.py_docs.md)

### `BartForConditionalGeneration`

Occurrences: 1

Context: ...orts generative question answering         using `BartForConditionalGeneration`         ```python         >>> import torch      ...

[View in documentation](modeling_mvp.py_docs.md)

### `BartLearnedPositionalEmbedding`

Occurrences: 1

Context: ...opied from transformers.models.bart.modeling_bart.BartLearnedPositionalEmbedding with Bart->Mvp class MvpLearnedPositionalEmbeddin...

[View in documentation](modeling_mvp.py_docs.md)

### `BaseModelOutput`

Occurrences: 6

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modeling_mvp.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPastAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Seq2S...

[View in documentation](modeling_mvp.py_docs.md)

### `Cache`

Occurrences: 10

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_mvp.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 5

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations import ACT2FN from ...

[View in documentation](modeling_mvp.py_docs.md)

### `DynamicCache`

Occurrences: 4

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_mvp.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_mvp.py_docs.md)

### `EncoderDecoderModel`

Occurrences: 1

Context: ...guage model is     used in combination with the [`EncoderDecoderModel`] framework.     """      def __init__(self, conf...

[View in documentation](modeling_mvp.py_docs.md)

### `FloatTensor`

Occurrences: 38

Context: ...rward(         self,         hidden_states: torch.FloatTensor,         attention_mask: torch.FloatTensor,      ...

[View in documentation](modeling_mvp.py_docs.md)

### `GenerationMixin`

Occurrences: 3

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import (     _pr...

[View in documentation](modeling_mvp.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 3

Context: ..._attention_mask, ) from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_mvp.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...tf-8 # Copyright 2022 The Fairseq Authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_mvp.py_docs.md)

### `LayerDrop`

Occurrences: 2

Context: ...coder_states + (hidden_states,)             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_mvp.py_docs.md)

### `LayerNorm`

Occurrences: 7

Context: ...         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropout = config.dro...

[View in documentation](modeling_mvp.py_docs.md)

### `LongTensor`

Occurrences: 34

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.T...

[View in documentation](modeling_mvp.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...              Whether or not to return a [`~utils.ModelOutput`] instead of a plain tuple.         """         o...

[View in documentation](modeling_mvp.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...    embed_dim,         )         self.layers = nn.ModuleList([MvpEncoderLayer(config) for _ in range(config.en...

[View in documentation](modeling_mvp.py_docs.md)

### `MvpAttention`

Occurrences: 4

Context: ...per().forward(position_ids + self.offset)   class MvpAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_mvp.py_docs.md)

### `MvpClassificationHead`

Occurrences: 2

Context: ..._bart.BartClassificationHead with Bart->MVP class MvpClassificationHead(nn.Module):     """Head for sentence-level classi...

[View in documentation](modeling_mvp.py_docs.md)

### `MvpConfig`

Occurrences: 11

Context: ...docstring, logging from .configuration_mvp import MvpConfig   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_mvp.py_docs.md)

### `MvpDecoder`

Occurrences: 3

Context: ...ates, attentions=all_attentions         )   class MvpDecoder(MvpPreTrainedModel):     """     Transformer deco...

[View in documentation](modeling_mvp.py_docs.md)

### `MvpDecoderLayer`

Occurrences: 3

Context: ...       return hidden_states, attn_weights   class MvpDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_mvp.py_docs.md)

### `MvpDecoderWrapper`

Occurrences: 2

Context: ...ling_bart.BartDecoderWrapper with Bart->Mvp class MvpDecoderWrapper(MvpPreTrainedModel):     """     This wrapper cla...

[View in documentation](modeling_mvp.py_docs.md)

### `MvpEncoder`

Occurrences: 2

Context: ...ds,         }         return dummy_inputs   class MvpEncoder(MvpPreTrainedModel):     """     Transformer enco...

[View in documentation](modeling_mvp.py_docs.md)

### `MvpEncoderLayer`

Occurrences: 3

Context: ...return attn_output, attn_weights_reshaped   class MvpEncoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_mvp.py_docs.md)

### `MvpForCausalLM`

Occurrences: 4

Context: ...     return self.decoder(*args, **kwargs)   class MvpForCausalLM(MvpPreTrainedModel, GenerationMixin):     _tied_w...

[View in documentation](modeling_mvp.py_docs.md)

### `MvpForConditionalGeneration`

Occurrences: 4

Context: ...or various text generation tasks.     """ ) class MvpForConditionalGeneration(MvpPreTrainedModel, GenerationMixin):     _tied_w...

[View in documentation](modeling_mvp.py_docs.md)

### `MvpForQuestionAnswering`

Occurrences: 4

Context: ...der_attentions,         )   @auto_docstring class MvpForQuestionAnswering(MvpPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_mvp.py_docs.md)

### `MvpForSequenceClassification`

Occurrences: 4

Context: ... output) e.g. for GLUE     tasks.     """ ) class MvpForSequenceClassification(MvpPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_mvp.py_docs.md)

### `MvpLearnedPositionalEmbedding`

Occurrences: 3

Context: ...rtLearnedPositionalEmbedding with Bart->Mvp class MvpLearnedPositionalEmbedding(nn.Embedding):     """     This module learns pos...

[View in documentation](modeling_mvp.py_docs.md)

### `MvpModel`

Occurrences: 5

Context: ...oss_attentions,         )   @auto_docstring class MvpModel(MvpPreTrainedModel):     _keys_to_ignore_on_load_...

[View in documentation](modeling_mvp.py_docs.md)

### `MvpPreTrainedModel`

Occurrences: 10

Context: ...(2)         return prompt   @auto_docstring class MvpPreTrainedModel(PreTrainedModel):     config: MvpConfig     base_...

[View in documentation](modeling_mvp.py_docs.md)

### `MvpPrompt`

Occurrences: 4

Context: ...dden_states)         return hidden_states   class MvpPrompt(nn.Module):     """Layer-wise prompt for encoder ...

[View in documentation](modeling_mvp.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ... and inputs_embeds is not None:             raise NotImplementedError(                 f"Passing input embeddings is cu...

[View in documentation](modeling_mvp.py_docs.md)

### `Optional`

Occurrences: 110

Context: ...rch MVP model."""  import math from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_mvp.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_mvp.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 12

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and                 [`PreTrainedTokenize...

[View in documentation](modeling_mvp.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch MVP model."""  import math from typing import Opt...

[View in documentation](modeling_mvp.py_docs.md)

### `ValueError`

Occurrences: 11

Context: ...en_id      if pad_token_id is None:         raise ValueError("self.model.config.pad_token_id has to be defined...

[View in documentation](modeling_mvp.py_docs.md)

### `__init__`

Occurrences: 28

Context: ...ings up to a fixed maximum size.     """      def __init__(self, num_embeddings: int, embedding_dim: int):  ...

[View in documentation](modeling_mvp.py_docs.md)

### `_resize_final_logits_bias`

Occurrences: 2

Context: ..., pad_to_multiple_of, mean_resizing)         self._resize_final_logits_bias(new_num_tokens)         return new_embeddings    ...

[View in documentation](modeling_mvp.py_docs.md)

### `activation_dropout`

Occurrences: 6

Context: ...= ACT2FN[config.activation_function]         self.activation_dropout = config.activation_dropout         self.fc1 = nn...

[View in documentation](modeling_mvp.py_docs.md)

### `activation_fn`

Occurrences: 4

Context: ...       self.dropout = config.dropout         self.activation_fn = ACT2FN[config.activation_function]         self...

[View in documentation](modeling_mvp.py_docs.md)

### `activation_function`

Occurrences: 2

Context: ...ropout         self.activation_fn = ACT2FN[config.activation_function]         self.activation_dropout = config.activat...

[View in documentation](modeling_mvp.py_docs.md)

### `add_cross_attention`

Occurrences: 1

Context: ... = MvpForCausalLM.from_pretrained("RUCAIBox/mvp", add_cross_attention=False)          >>> inputs = tokenizer("Hello, my...

[View in documentation](modeling_mvp.py_docs.md)

### `all_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_mvp.py_docs.md)

### `all_cross_attentions`

Occurrences: 4

Context: ...attns = () if output_attentions else None         all_cross_attentions = () if (output_attentions and encoder_hidden_sta...

[View in documentation](modeling_mvp.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...mpt(prompt_ids)          # decoder layers         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_mvp.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_mvp.py_docs.md)

### `answer_end_index`

Occurrences: 2

Context: ...index = outputs.start_logits.argmax()         >>> answer_end_index = outputs.end_logits.argmax()          >>> predic...

[View in documentation](modeling_mvp.py_docs.md)

### `answer_start_index`

Occurrences: 2

Context: ...   ...     outputs = model(**inputs)          >>> answer_start_index = outputs.start_logits.argmax()         >>> answe...

[View in documentation](modeling_mvp.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...coder_attention_heads,             dropout=config.attention_dropout,         )         self.self_attn_layer_norm = nn...

[View in documentation](modeling_mvp.py_docs.md)

### `attention_mask`

Occurrences: 48

Context: ... past_key_values: Optional[Cache] = None,         attention_mask: Optional[torch.Tensor] = None,         attn_prom...

[View in documentation](modeling_mvp.py_docs.md)

### `attn_output`

Occurrences: 14

Context: ... p=self.dropout, training=self.training)          attn_output = torch.bmm(attn_probs, value_states)          if...

[View in documentation](modeling_mvp.py_docs.md)

### `attn_probs`

Occurrences: 2

Context: ...            attn_weights_reshaped = None          attn_probs = nn.functional.dropout(attn_weights, p=self.drop...

[View in documentation](modeling_mvp.py_docs.md)

### `attn_prompt`

Occurrences: 8

Context: ...tion_mask: Optional[torch.Tensor] = None,         attn_prompt: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_mvp.py_docs.md)

### `attn_weights`

Occurrences: 16

Context: ...pe)          src_len = key_states.size(1)         attn_weights = torch.bmm(query_states, key_states.transpose(1,...

[View in documentation](modeling_mvp.py_docs.md)

### `attn_weights_reshaped`

Occurrences: 4

Context: ...nd have to be reused in the following             attn_weights_reshaped = attn_weights.view(bsz, self.num_heads, tgt_len,...

[View in documentation](modeling_mvp.py_docs.md)

### `auto_docstring`

Occurrences: 11

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_mvp import MvpConfig...

[View in documentation](modeling_mvp.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...Model(PreTrainedModel):     config: MvpConfig     base_model_prefix = "model"     supports_gradient_checkpointing = T...

[View in documentation](modeling_mvp.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...**inputs)          >>> generated_text = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](modeling_mvp.py_docs.md)

### `batch_size`

Occurrences: 21

Context: ...         input_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):                 Indices of i...

[View in documentation](modeling_mvp.py_docs.md)

### `cache`

Occurrences: 3

Context: ...can subsequently re-use all key/value_states from cache                     curr_past_key_values = past_k...

[View in documentation](modeling_mvp.py_docs.md)

### `cache_position`

Occurrences: 18

Context: ...         output_attentions: bool = False,         cache_position: Optional[torch.Tensor] = None,     ) -> tuple[to...

[View in documentation](modeling_mvp.py_docs.md)

### `cache_utils`

Occurrences: 2

Context: ...SELoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_mvp.py_docs.md)

### `clamp_value`

Occurrences: 3

Context: ...isnan(hidden_states).any()         ):             clamp_value = torch.finfo(hidden_states.dtype).max - 1000    ...

[View in documentation](modeling_mvp.py_docs.md)

### `classification_head`

Occurrences: 3

Context: ...       self.model = MvpModel(config)         self.classification_head = MvpClassificationHead(             config.d_mod...

[View in documentation](modeling_mvp.py_docs.md)

### `classifier_dropout`

Occurrences: 1

Context: ...            config.num_labels,             config.classifier_dropout,         )          # Initialize weights and appl...

[View in documentation](modeling_mvp.py_docs.md)

### `configuration_mvp`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_mvp import MvpConfig   logger = logging.get_logger(__...

[View in documentation](modeling_mvp.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_mvp.py_docs.md)

### `cross_attentions`

Occurrences: 12

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_states = curr_past_key_values.lay...

[View in documentation](modeling_mvp.py_docs.md)

### `cross_attn_prompt`

Occurrences: 9

Context: ...tn_prompt: Optional[torch.Tensor] = None,         cross_attn_prompt: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_mvp.py_docs.md)

### `cross_attn_weights`

Occurrences: 3

Context: ..._states)          # Cross-Attention Block         cross_attn_weights = None         if encoder_hidden_states is not No...

[View in documentation](modeling_mvp.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...l key/value_states from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_mvp.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_mvp.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     The MVP Model with a language modeling he...

[View in documentation](modeling_mvp.py_docs.md)

### `d_model`

Occurrences: 15

Context: ...uper().__init__()         self.embed_dim = config.d_model         self.self_attn = MvpAttention(           ...

[View in documentation](modeling_mvp.py_docs.md)

### `dec_attn`

Occurrences: 2

Context: ...ts of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(         ...

[View in documentation](modeling_mvp.py_docs.md)

### `dec_features`

Occurrences: 2

Context: ...        )          # decoder outputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         d...

[View in documentation](modeling_mvp.py_docs.md)

### `dec_hidden`

Occurrences: 2

Context: ...tputs consists of (dec_features, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder...

[View in documentation](modeling_mvp.py_docs.md)

### `decoder_attention_heads`

Occurrences: 6

Context: ..._dim=self.embed_dim,             num_heads=config.decoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_mvp.py_docs.md)

### `decoder_attention_mask`

Occurrences: 15

Context: ...t_ids: Optional[torch.LongTensor] = None,         decoder_attention_mask: Optional[torch.LongTensor] = None,         encod...

[View in documentation](modeling_mvp.py_docs.md)

### `decoder_attentions`

Occurrences: 7

Context: ...states=decoder_outputs.hidden_states,             decoder_attentions=decoder_outputs.attentions,             cross_att...

[View in documentation](modeling_mvp.py_docs.md)

### `decoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.decoder_ffn_dim)         self.fc2 = nn.Linear(config.decoder_ffn_...

[View in documentation](modeling_mvp.py_docs.md)

### `decoder_hidden_states`

Occurrences: 7

Context: ...lues=decoder_outputs.past_key_values,             decoder_hidden_states=decoder_outputs.hidden_states,             decode...

[View in documentation](modeling_mvp.py_docs.md)

### `decoder_input_ids`

Occurrences: 47

Context: ...sed, the user can optionally input only the last `decoder_input_ids` (those                 that don't have their pas...

[View in documentation](modeling_mvp.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 17

Context: ...or("You cannot specify both decoder_input_ids and decoder_inputs_embeds at the same time")         elif input_ids is not ...

[View in documentation](modeling_mvp.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...n_states is not None) else None          for idx, decoder_layer in enumerate(self.layers):             # add Laye...

[View in documentation](modeling_mvp.py_docs.md)

### `decoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.decoder_layerdrop         self.padding_idx = config.pad_token_id   ...

[View in documentation](modeling_mvp.py_docs.md)

### `decoder_layers`

Occurrences: 4

Context: ..."""     Transformer decoder consisting of *config.decoder_layers* layers. Each layer is a [`MvpDecoderLayer`]     ...

[View in documentation](modeling_mvp.py_docs.md)

### `decoder_outputs`

Occurrences: 7

Context: ...s, past_key_values, dec_hidden, dec_attn)         decoder_outputs = self.decoder(             input_ids=decoder_inp...

[View in documentation](modeling_mvp.py_docs.md)

### `decoder_start_token_id`

Occurrences: 5

Context: ...right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     Shift input ids one token to t...

[View in documentation](modeling_mvp.py_docs.md)

### `dropout_probability`

Occurrences: 4

Context: ...lse             if self.training:                 dropout_probability = torch.rand([])                 if dropout_proba...

[View in documentation](modeling_mvp.py_docs.md)

### `dummy_inputs`

Occurrences: 3

Context: ...dient_checkpointing = True      @property     def dummy_inputs(self):         pad_token = self.config.pad_token_...

[View in documentation](modeling_mvp.py_docs.md)

### `embed_dim`

Occurrences: 42

Context: ...paper"""      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: Op...

[View in documentation](modeling_mvp.py_docs.md)

### `embed_pos`

Occurrences: 2

Context: ...bed_tokens(input_ids) * self.embed_scale          embed_pos = self.embed_positions(input)          hidden_sta...

[View in documentation](modeling_mvp.py_docs.md)

### `embed_positions`

Occurrences: 4

Context: ..._size, embed_dim, self.padding_idx)          self.embed_positions = MvpLearnedPositionalEmbedding(             conf...

[View in documentation](modeling_mvp.py_docs.md)

### `embed_scale`

Occurrences: 4

Context: ...ons = config.max_position_embeddings         self.embed_scale = math.sqrt(embed_dim) if config.scale_embedding ...

[View in documentation](modeling_mvp.py_docs.md)

### `embed_tokens`

Occurrences: 14

Context: ...r`].      Args:         config: MvpConfig         embed_tokens (nn.Embedding): output embedding         use_prom...

[View in documentation](modeling_mvp.py_docs.md)

### `embedding_dim`

Occurrences: 2

Context: ... """      def __init__(self, num_embeddings: int, embedding_dim: int):         # Mvp is set up so that if padding...

[View in documentation](modeling_mvp.py_docs.md)

### `encoder_attention_heads`

Occurrences: 3

Context: ..._dim=self.embed_dim,             num_heads=config.encoder_attention_heads,             dropout=config.attention_dropout,   ...

[View in documentation](modeling_mvp.py_docs.md)

### `encoder_attention_mask`

Occurrences: 14

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         self_attn...

[View in documentation](modeling_mvp.py_docs.md)

### `encoder_attentions`

Occurrences: 7

Context: ...states=encoder_outputs.hidden_states,             encoder_attentions=encoder_outputs.attentions,         )   @auto_doc...

[View in documentation](modeling_mvp.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ..._norm = nn.LayerNorm(self.embed_dim)         self.encoder_attn = MvpAttention(             self.embed_dim,      ...

[View in documentation](modeling_mvp.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 2

Context: ...      layer_idx=layer_idx,         )         self.encoder_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.fc1 =...

[View in documentation](modeling_mvp.py_docs.md)

### `encoder_ffn_dim`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.encoder_ffn_dim)         self.fc2 = nn.Linear(config.encoder_ffn_...

[View in documentation](modeling_mvp.py_docs.md)

### `encoder_hidden_states`

Occurrences: 22

Context: ...tion_mask: Optional[torch.Tensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modeling_mvp.py_docs.md)

### `encoder_last_hidden_state`

Occurrences: 7

Context: ...ons=decoder_outputs.cross_attentions,             encoder_last_hidden_state=encoder_outputs.last_hidden_state,             en...

[View in documentation](modeling_mvp.py_docs.md)

### `encoder_layer`

Occurrences: 2

Context: ... if output_attentions else None          for idx, encoder_layer in enumerate(self.layers):             if output_...

[View in documentation](modeling_mvp.py_docs.md)

### `encoder_layerdrop`

Occurrences: 1

Context: ... = config.dropout         self.layerdrop = config.encoder_layerdrop          embed_dim = config.d_model         self....

[View in documentation](modeling_mvp.py_docs.md)

### `encoder_layers`

Occurrences: 3

Context: ..."""     Transformer encoder consisting of *config.encoder_layers* self attention layers. Each layer is a     [`Mvp...

[View in documentation](modeling_mvp.py_docs.md)

### `encoder_outputs`

Occurrences: 25

Context: ..._mask: Optional[torch.LongTensor] = None,         encoder_outputs: Optional[list[torch.FloatTensor]] = None,       ...

[View in documentation](modeling_mvp.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, encoder_sequence_length, hidden_size)`, *optional*):                 Sequ...

[View in documentation](modeling_mvp.py_docs.md)

### `encoder_states`

Occurrences: 7

Context: ...ask(attention_mask, inputs_embeds.dtype)          encoder_states = () if output_hidden_states else None         al...

[View in documentation](modeling_mvp.py_docs.md)

### `end_logits`

Occurrences: 8

Context: ...s.argmax()         >>> answer_end_index = outputs.end_logits.argmax()          >>> predict_answer_tokens = inp...

[View in documentation](modeling_mvp.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_mvp.py_docs.md)

### `end_positions`

Occurrences: 10

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         input...

[View in documentation](modeling_mvp.py_docs.md)

### `eos_mask`

Occurrences: 3

Context: ...states = outputs[0]  # last hidden state          eos_mask = input_ids.eq(self.config.eos_token_id).to(hidde...

[View in documentation](modeling_mvp.py_docs.md)

### `eos_token_id`

Occurrences: 5

Context: ...ary#decoder-input-ids)              Mvp uses the `eos_token_id` as the starting token for `decoder_input_ids` ge...

[View in documentation](modeling_mvp.py_docs.md)

### `extra_bias`

Occurrences: 2

Context: ...ias[:, :new_num_tokens]         else:             extra_bias = torch.zeros((1, new_num_tokens - old_num_tokens...

[View in documentation](modeling_mvp.py_docs.md)

### `final_layer_norm`

Occurrences: 4

Context: ...fig.encoder_ffn_dim, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim)      def forward( ...

[View in documentation](modeling_mvp.py_docs.md)

### `final_logits_bias`

Occurrences: 8

Context: ...odel):     _keys_to_ignore_on_load_unexpected = ["final_logits_bias"]     _tied_weights_keys = {         "encoder.emb...

[View in documentation](modeling_mvp.py_docs.md)

### `forward`

Occurrences: 15

Context: ...embeddings + self.offset, embedding_dim)      def forward(         self, input_ids: torch.Tensor, past_key_...

[View in documentation](modeling_mvp.py_docs.md)

### `from_pretrained`

Occurrences: 8

Context: ...Generation          >>> tokenizer = AutoTokenizer.from_pretrained("RUCAIBox/mvp")         >>> model = MvpForConditi...

[View in documentation](modeling_mvp.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...        >>> with torch.no_grad():         ...     generated_ids = model.generate(**inputs)          >>> generated...

[View in documentation](modeling_mvp.py_docs.md)

### `generated_text`

Occurrences: 1

Context: ...rated_ids = model.generate(**inputs)          >>> generated_text = tokenizer.batch_decode(generated_ids, skip_spec...

[View in documentation](modeling_mvp.py_docs.md)

### `get_decoder`

Occurrences: 3

Context: ...         return self.model.get_encoder()      def get_decoder(self):         return self.model.get_decoder()   ...

[View in documentation](modeling_mvp.py_docs.md)

### `get_encoder`

Occurrences: 3

Context: ... self.decoder.embed_tokens = self.shared      def get_encoder(self):         return self.encoder      def set_l...

[View in documentation](modeling_mvp.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.shared      def set_in...

[View in documentation](modeling_mvp.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...iguration_mvp import MvpConfig   logger = logging.get_logger(__name__)   # Copied from transformers.models.bar...

[View in documentation](modeling_mvp.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         a...

[View in documentation](modeling_mvp.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...oder_attention_heads,             )          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_mvp.py_docs.md)

### `head_dim`

Occurrences: 15

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads          if (self.head_d...

[View in documentation](modeling_mvp.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`, *optional*):                 Optionally, inste...

[View in documentation](modeling_mvp.py_docs.md)

### `hidden_state`

Occurrences: 1

Context: ...rom the config (stored in the class) rather than `hidden_state` because `attn_output` can be         # partition...

[View in documentation](modeling_mvp.py_docs.md)

### `hidden_states`

Occurrences: 122

Context: ...ias=bias)      def forward(         self,         hidden_states: torch.Tensor,         key_value_states: Optional...

[View in documentation](modeling_mvp.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_mvp.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_mvp.py_docs.md)

### `inner_dim`

Occurrences: 3

Context: ...__(         self,         input_dim: int,         inner_dim: int,         num_classes: int,         pooler_dr...

[View in documentation](modeling_mvp.py_docs.md)

### `input_dim`

Occurrences: 2

Context: ...asks."""      def __init__(         self,         input_dim: int,         inner_dim: int,         num_classes...

[View in documentation](modeling_mvp.py_docs.md)

### `input_ids`

Occurrences: 65

Context: ...ng_bart.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_t...

[View in documentation](modeling_mvp.py_docs.md)

### `input_shape`

Occurrences: 8

Context: ...t None:             input = input_ids             input_shape = input.shape             input_ids = input_ids.v...

[View in documentation](modeling_mvp.py_docs.md)

### `inputs_embeds`

Occurrences: 42

Context: ...tion_mask: Optional[torch.Tensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modeling_mvp.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None          bsz, tgt_...

[View in documentation](modeling_mvp.py_docs.md)

### `is_decoder`

Occurrences: 6

Context: ...,         dropout: Optional[float] = 0.0,         is_decoder: Optional[bool] = False,         bias: Optional[b...

[View in documentation](modeling_mvp.py_docs.md)

### `is_encoder_decoder`

Occurrences: 2

Context: ... encoder_hidden_states is not None or self.config.is_encoder_decoder                 else DynamicCache(config=self.con...

[View in documentation](modeling_mvp.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...elf.q_proj(hidden_states) * self.scaling          is_updated = False         if past_key_values is not None:  ...

[View in documentation](modeling_mvp.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...         self.layer_idx = layer_idx          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_mvp.py_docs.md)

### `key_states`

Occurrences: 12

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_mvp.py_docs.md)

### `key_value_states`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_mvp.py_docs.md)

### `kv_cache`

Occurrences: 1

Context: ...uide](https://huggingface.co/docs/transformers/en/kv_cache).                  Contains pre-computed hidden-s...

[View in documentation](modeling_mvp.py_docs.md)

### `last_hidden_state`

Occurrences: 6

Context: ...None)         return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=encoder_states, atte...

[View in documentation](modeling_mvp.py_docs.md)

### `layer_idx`

Occurrences: 14

Context: ...lse,         bias: Optional[bool] = True,         layer_idx: Optional[bool] = None,     ):         super().__...

[View in documentation](modeling_mvp.py_docs.md)

### `layer_outputs`

Occurrences: 8

Context: ...p = True              if to_drop:                 layer_outputs = (None, None)             else:                 ...

[View in documentation](modeling_mvp.py_docs.md)

### `layer_state`

Occurrences: 1

Context: ...     # decoder outputs consists of (dec_features, layer_state, dec_hidden, dec_attn)         outputs = self.mod...

[View in documentation](modeling_mvp.py_docs.md)

### `layernorm_embedding`

Occurrences: 4

Context: ... _ in range(config.encoder_layers)])         self.layernorm_embedding = nn.LayerNorm(embed_dim)          self.use_promp...

[View in documentation](modeling_mvp.py_docs.md)

### `lm_head`

Occurrences: 8

Context: ...rationMixin):     _tied_weights_keys = {         "lm_head.weight": "model.shared.weight",     }      def __...

[View in documentation](modeling_mvp.py_docs.md)

### `lm_logits`

Occurrences: 4

Context: ... cache_position=cache_position,         )         lm_logits = self.lm_head(outputs[0]) + self.final_logits_bi...

[View in documentation](modeling_mvp.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,     ) -> Union[tup...

[View in documentation](modeling_mvp.py_docs.md)

### `loss_fct`

Occurrences: 14

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             masked_lm_loss =...

[View in documentation](modeling_mvp.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...in labels by `pad_token_id`     shifted_input_ids.masked_fill_(shifted_input_ids == -100, pad_token_id)      ret...

[View in documentation](modeling_mvp.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...ead(outputs[0]) + self.final_logits_bias          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_mvp.py_docs.md)

### `math`

Occurrences: 3

Context: ...der the License. """PyTorch MVP model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_mvp.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...ken_id         self.max_source_positions = config.max_position_embeddings         self.embed_scale = math.sqrt(embed_dim) i...

[View in documentation](modeling_mvp.py_docs.md)

### `max_source_positions`

Occurrences: 1

Context: ...lf.padding_idx = config.pad_token_id         self.max_source_positions = config.max_position_embeddings         self.emb...

[View in documentation](modeling_mvp.py_docs.md)

### `max_target_positions`

Occurrences: 1

Context: ...lf.padding_idx = config.pad_token_id         self.max_target_positions = config.max_position_embeddings         self.emb...

[View in documentation](modeling_mvp.py_docs.md)

### `mean_resizing`

Occurrences: 2

Context: ...s: int, pad_to_multiple_of: Optional[int] = None, mean_resizing: bool = True     ) -> nn.Embedding:         new_e...

[View in documentation](modeling_mvp.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import (     _prepare_4d_attention_mask,     _pre...

[View in documentation](modeling_mvp.py_docs.md)

### `modeling_bart`

Occurrences: 4

Context: ..._name__)   # Copied from transformers.models.bart.modeling_bart.shift_tokens_right def shift_tokens_right(input_i...

[View in documentation](modeling_mvp.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...     _prepare_4d_causal_attention_mask, ) from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_mvp.py_docs.md)

### `modeling_mvp`

Occurrences: 4

Context: ...ant to change padding behavior, you should read [`modeling_mvp._prepare_decoder_attention_mask`]             and...

[View in documentation](modeling_mvp.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_mvp.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...t,     Seq2SeqSequenceClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_mvp.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_mvp.py_docs.md)

### `new_bias`

Occurrences: 3

Context: ... if new_num_tokens <= old_num_tokens:             new_bias = self.final_logits_bias[:, :new_num_tokens]     ...

[View in documentation](modeling_mvp.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...izing: bool = True     ) -> nn.Embedding:         new_embeddings = super().resize_token_embeddings(new_num_tokens,...

[View in documentation](modeling_mvp.py_docs.md)

### `new_num_tokens`

Occurrences: 7

Context: ...)      def resize_token_embeddings(         self, new_num_tokens: int, pad_to_multiple_of: Optional[int] = None, m...

[View in documentation](modeling_mvp.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ... right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifted_input_ids[:, 1:] = i...

[View in documentation](modeling_mvp.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ...ne-tuned         ```python         >>> with torch.no_grad():         ...     generated_ids = model.generate...

[View in documentation](modeling_mvp.py_docs.md)

### `num_classes`

Occurrences: 2

Context: ...  input_dim: int,         inner_dim: int,         num_classes: int,         pooler_dropout: float,     ):      ...

[View in documentation](modeling_mvp.py_docs.md)

### `num_embeddings`

Occurrences: 5

Context: ...xed maximum size.     """      def __init__(self, num_embeddings: int, embedding_dim: int):         # Mvp is set u...

[View in documentation](modeling_mvp.py_docs.md)

### `num_heads`

Occurrences: 28

Context: ...__(         self,         embed_dim: int,         num_heads: int,         dropout: Optional[float] = 0.0,    ...

[View in documentation](modeling_mvp.py_docs.md)

### `num_labels`

Occurrences: 15

Context: ...l,             config.d_model,             config.num_labels,             config.classifier_dropout,         )...

[View in documentation](modeling_mvp.py_docs.md)

### `num_layers`

Occurrences: 5

Context: ...er or decoder."""      def __init__(self, config, num_layers, num_heads):         super().__init__()         s...

[View in documentation](modeling_mvp.py_docs.md)

### `old_num_tokens`

Occurrences: 3

Context: ..._bias(self, new_num_tokens: int) -> None:         old_num_tokens = self.final_logits_bias.shape[-1]         if new...

[View in documentation](modeling_mvp.py_docs.md)

### `out_proj`

Occurrences: 4

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_mvp.py_docs.md)

### `output_attentions`

Occurrences: 59

Context: ...tn_prompt: Optional[torch.Tensor] = None,         output_attentions: bool = False,         cache_position: Optional[t...

[View in documentation](modeling_mvp.py_docs.md)

### `output_hidden_states`

Occurrences: 43

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_mvp.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 2

Context: ...en_embeddings(         self, new_num_tokens: int, pad_to_multiple_of: Optional[int] = None, mean_resizing: bool = True...

[View in documentation](modeling_mvp.py_docs.md)

### `pad_token`

Occurrences: 3

Context: ...    @property     def dummy_inputs(self):         pad_token = self.config.pad_token_id         input_ids = to...

[View in documentation](modeling_mvp.py_docs.md)

### `pad_token_id`

Occurrences: 12

Context: ...t def shift_tokens_right(input_ids: torch.Tensor, pad_token_id: int, decoder_start_token_id: int):     """     S...

[View in documentation](modeling_mvp.py_docs.md)

### `padding_idx`

Occurrences: 7

Context: ...ing_dim: int):         # Mvp is set up so that if padding_idx is specified then offset the embedding ids by 2  ...

[View in documentation](modeling_mvp.py_docs.md)

### `past_key_values`

Occurrences: 58

Context: ...ue_states: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_mvp.py_docs.md)

### `past_key_values_length`

Occurrences: 6

Context: ...f forward(         self, input_ids: torch.Tensor, past_key_values_length: int = 0, position_ids: Optional[torch.Tensor] = ...

[View in documentation](modeling_mvp.py_docs.md)

### `pooler_dropout`

Occurrences: 2

Context: ...inner_dim: int,         num_classes: int,         pooler_dropout: float,     ):         super().__init__()        ...

[View in documentation](modeling_mvp.py_docs.md)

### `position_ids`

Occurrences: 6

Context: ...s: torch.Tensor, past_key_values_length: int = 0, position_ids: Optional[torch.Tensor] = None     ):         """...

[View in documentation](modeling_mvp.py_docs.md)

### `post_init`

Occurrences: 7

Context: ...e weights and apply final processing         self.post_init()      def forward(         self,         input_i...

[View in documentation](modeling_mvp.py_docs.md)

### `predict_answer`

Occurrences: 1

Context: ...r_start_index : answer_end_index + 1]         >>> predict_answer = tokenizer.decode(predict_answer_tokens)        ...

[View in documentation](modeling_mvp.py_docs.md)

### `predict_answer_tokens`

Occurrences: 2

Context: ..._index = outputs.end_logits.argmax()          >>> predict_answer_tokens = inputs.input_ids[0, answer_start_index : answer...

[View in documentation](modeling_mvp.py_docs.md)

### `predicted_class_id`

Occurrences: 1

Context: ...     logits = model(**inputs).logits          >>> predicted_class_id = logits.argmax()         ```         """        ...

[View in documentation](modeling_mvp.py_docs.md)

### `prepare_decoder_input_ids_from_labels`

Occurrences: 1

Context: ...ns=outputs.encoder_attentions,         )      def prepare_decoder_input_ids_from_labels(self, labels: torch.Tensor):         return shift...

[View in documentation](modeling_mvp.py_docs.md)

### `pro_len`

Occurrences: 3

Context: ...ape                 `(2, encoder_attention_heads, pro_len, head_dim)`.             output_attentions (`bool...

[View in documentation](modeling_mvp.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.config.num_label...

[View in documentation](modeling_mvp.py_docs.md)

### `proj_shape`

Occurrences: 4

Context: ...[prompt_mask, attention_mask], dim=(-1))          proj_shape = (bsz * self.num_heads, -1, self.head_dim)      ...

[View in documentation](modeling_mvp.py_docs.md)

### `prompt_embedding`

Occurrences: 2

Context: ...opout = nn.Dropout(p=config.dropout)         self.prompt_embedding = nn.Embedding(config.prompt_length, config.d_mod...

[View in documentation](modeling_mvp.py_docs.md)

### `prompt_ids`

Occurrences: 7

Context: ...config.d_model),         )      def forward(self, prompt_ids: torch.Tensor) -> tuple[torch.Tensor]:         pr...

[View in documentation](modeling_mvp.py_docs.md)

### `prompt_length`

Occurrences: 10

Context: ...m_heads):         super().__init__()         self.prompt_length = config.prompt_length         self.num_layers = ...

[View in documentation](modeling_mvp.py_docs.md)

### `prompt_mask`

Occurrences: 2

Context: ...   if attention_mask is not None:                 prompt_mask = torch.zeros(bsz, 1, tgt_len, attn_prompt[0].siz...

[View in documentation](modeling_mvp.py_docs.md)

### `prompt_mid_dim`

Occurrences: 2

Context: ...ial(             nn.Linear(config.d_model, config.prompt_mid_dim),             nn.GELU(),             nn.Linear(co...

[View in documentation](modeling_mvp.py_docs.md)

### `prompt_trans`

Occurrences: 2

Context: ...onfig.prompt_length, config.d_model)         self.prompt_trans = nn.Sequential(             nn.Linear(config.d_m...

[View in documentation](modeling_mvp.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_mvp.py_docs.md)

### `qa_outputs`

Occurrences: 3

Context: ...       self.model = MvpModel(config)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_mvp.py_docs.md)

### `query_states`

Occurrences: 6

Context: ...n_states.size()          # get query proj         query_states = self.q_proj(hidden_states) * self.scaling      ...

[View in documentation](modeling_mvp.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...       self.model = MvpModel(config)         self.register_buffer("final_logits_bias", torch.zeros((1, self.model.s...

[View in documentation](modeling_mvp.py_docs.md)

### `requires_grad_`

Occurrences: 8

Context: ... make sure that `use_prompt=True`."          self.requires_grad_(False)         self.encoder.self_attn_prompt.requ...

[View in documentation](modeling_mvp.py_docs.md)

### `resize_token_embeddings`

Occurrences: 2

Context: ...         return self.model.get_decoder()      def resize_token_embeddings(         self, new_num_tokens: int, pad_to_multip...

[View in documentation](modeling_mvp.py_docs.md)

### `return_dict`

Occurrences: 51

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,     ) -> Union[tuple, Bas...

[View in documentation](modeling_mvp.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...o it if these are your reasons.",         ...     return_tensors="pt",         ... )         >>> labels = tokenize...

[View in documentation](modeling_mvp.py_docs.md)

### `scale_embedding`

Occurrences: 2

Context: ...self.embed_scale = math.sqrt(embed_dim) if config.scale_embedding else 1.0          self.embed_tokens = nn.Embeddin...

[View in documentation](modeling_mvp.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_mvp.py_docs.md)

### `self_attn`

Occurrences: 4

Context: ...     self.embed_dim = config.d_model         self.self_attn = MvpAttention(             embed_dim=self.embed_...

[View in documentation](modeling_mvp.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 4

Context: ...=config.attention_dropout,         )         self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)         self.dropo...

[View in documentation](modeling_mvp.py_docs.md)

### `self_attn_prompt`

Occurrences: 18

Context: ...       attention_mask: torch.FloatTensor,         self_attn_prompt: torch.FloatTensor,         output_attentions: Op...

[View in documentation](modeling_mvp.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_mvp.py_docs.md)

### `sentence_representation`

Occurrences: 2

Context: ...t have the same number of <eos> tokens.")         sentence_representation = hidden_states[eos_mask, :].view(hidden_states.s...

[View in documentation](modeling_mvp.py_docs.md)

### `seq_len`

Occurrences: 7

Context: ...        if position_ids is None:             bsz, seq_len = input_ids.shape[:2]             position_ids = ...

[View in documentation](modeling_mvp.py_docs.md)

### `sequence_length`

Occurrences: 9

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):                 Indices of input sequence tok...

[View in documentation](modeling_mvp.py_docs.md)

### `sequence_output`

Occurrences: 2

Context: ...      return_dict=return_dict,         )          sequence_output = outputs[0]          logits = self.qa_outputs(se...

[View in documentation](modeling_mvp.py_docs.md)

### `set_decoder`

Occurrences: 1

Context: ... self.model.decoder.embed_tokens = value      def set_decoder(self, decoder):         self.model.decoder = deco...

[View in documentation](modeling_mvp.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ...ddings(self):         return self.shared      def set_input_embeddings(self, value):         self.shared = value        ...

[View in documentation](modeling_mvp.py_docs.md)

### `set_lightweight_tuning`

Occurrences: 9

Context: ...coder(self):         return self.encoder      def set_lightweight_tuning(self):         assert self.use_prompt, "If you wa...

[View in documentation](modeling_mvp.py_docs.md)

### `shift_tokens_right`

Occurrences: 5

Context: ...opied from transformers.models.bart.modeling_bart.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, p...

[View in documentation](modeling_mvp.py_docs.md)

### `shifted_input_ids`

Occurrences: 6

Context: ...ift input ids one token to the right.     """     shifted_input_ids = input_ids.new_zeros(input_ids.shape)     shifte...

[View in documentation](modeling_mvp.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_mvp.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...ated_text = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)         ```         """         return_dict...

[View in documentation](modeling_mvp.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...]         # Only compute necessary logits         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_mvp.py_docs.md)

### `src_len`

Occurrences: 12

Context: ...ates = value_states.reshape(*proj_shape)          src_len = key_states.size(1)         attn_weights = torch...

[View in documentation](modeling_mvp.py_docs.md)

### `src_seq_len`

Occurrences: 2

Context: ...        # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepare_4d_attenti...

[View in documentation](modeling_mvp.py_docs.md)

### `start_logits`

Occurrences: 9

Context: ...inputs)          >>> answer_start_index = outputs.start_logits.argmax()         >>> answer_end_index = outputs.e...

[View in documentation](modeling_mvp.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_mvp.py_docs.md)

### `start_positions`

Occurrences: 10

Context: ...Optional[list[torch.FloatTensor]] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_mvp.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...ig: MvpConfig     base_model_prefix = "model"     supports_gradient_checkpointing = True      @property     def dummy_inputs(self):...

[View in documentation](modeling_mvp.py_docs.md)

### `target_end_index`

Occurrences: 2

Context: ...rget_start_index = torch.tensor([18])         >>> target_end_index = torch.tensor([19])          >>> loss = model(**...

[View in documentation](modeling_mvp.py_docs.md)

### `target_sequence_length`

Occurrences: 8

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, target_sequence_length)`, *optional*):             Indices of decoder in...

[View in documentation](modeling_mvp.py_docs.md)

### `target_start_index`

Occurrences: 2

Context: ...   return_tensors="pt",         ... )         >>> target_start_index = torch.tensor([18])         >>> target_end_index...

[View in documentation](modeling_mvp.py_docs.md)

### `tgt_len`

Occurrences: 19

Context: ...tion = key_value_states is not None          bsz, tgt_len, _ = hidden_states.size()          # get query pr...

[View in documentation](modeling_mvp.py_docs.md)

### `tgt_seq_len`

Occurrences: 2

Context: ...ot None:             # [bsz, seq_len] -> [bsz, 1, tgt_seq_len, src_seq_len]             attention_mask = _prepa...

[View in documentation](modeling_mvp.py_docs.md)

### `to_drop`

Occurrences: 3

Context: ...co/papers/1909.11556 for description)             to_drop = False             if self.training:            ...

[View in documentation](modeling_mvp.py_docs.md)

### `torch`

Occurrences: 147

Context: ...t math from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_mvp.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_mvp.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_mvp.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.bart.modeling_bart.shift_tokens_right def ...

[View in documentation](modeling_mvp.py_docs.md)

### `transformers.models.bart.modeling_bart.BartClassificationHead`

Occurrences: 1

Context: ..._weights)          return outputs   # Copied from transformers.models.bart.modeling_bart.BartClassificationHead with Bart->MVP class MvpClassificationHead(nn.Mod...

[View in documentation](modeling_mvp.py_docs.md)

### `transformers.models.bart.modeling_bart.BartDecoderWrapper`

Occurrences: 1

Context: ...uts.encoder_attentions,         )   # Copied from transformers.models.bart.modeling_bart.BartDecoderWrapper with Bart->Mvp class MvpDecoderWrapper(MvpPreTrai...

[View in documentation](modeling_mvp.py_docs.md)

### `transformers.models.bart.modeling_bart.BartLearnedPositionalEmbedding`

Occurrences: 1

Context: ...id)      return shifted_input_ids   # Copied from transformers.models.bart.modeling_bart.BartLearnedPositionalEmbedding with Bart->Mvp class MvpLearnedPositionalEmbeddin...

[View in documentation](modeling_mvp.py_docs.md)

### `transformers.models.bart.modeling_bart.shift_tokens_right`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.bart.modeling_bart.shift_tokens_right def shift_tokens_right(input_ids: torch.Tensor, p...

[View in documentation](modeling_mvp.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense. """PyTorch MVP model."""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_mvp.py_docs.md)

### `unique_consecutive`

Occurrences: 1

Context: ...d).to(hidden_states.device)          if len(torch.unique_consecutive(eos_mask.sum(1))) > 1:             raise ValueErr...

[View in documentation](modeling_mvp.py_docs.md)

### `use_cache`

Occurrences: 39

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = True,         cache_position: O...

[View in documentation](modeling_mvp.py_docs.md)

### `use_prompt`

Occurrences: 21

Context: ...d_tokens (nn.Embedding): output embedding         use_prompt (bool): whether to use prompt     """      def __...

[View in documentation](modeling_mvp.py_docs.md)

### `use_return_dict`

Occurrences: 7

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # retrieve input_ids and inputs_embeds  ...

[View in documentation](modeling_mvp.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_mvp.py_docs.md)

### `value_states`

Occurrences: 13

Context: ... generated id, we can subsequently re-use all key/value_states from cache                     curr_past_key_valu...

[View in documentation](modeling_mvp.py_docs.md)

### `vocab_size`

Occurrences: 12

Context: ...          self.embed_tokens = nn.Embedding(config.vocab_size, embed_dim, self.padding_idx)          self.embed...

[View in documentation](modeling_mvp.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache=True` is incompa...

[View in documentation](modeling_mvp.py_docs.md)

