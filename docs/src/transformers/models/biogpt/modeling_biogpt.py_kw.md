# Keywords: modeling_biogpt.py

**File**: `src/transformers/models/biogpt/modeling_biogpt.py`
**Keywords extracted**: 183

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...sEntropyLoss, MSELoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_biogpt.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_biogpt.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ... torch import torch.nn as nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations i...

[View in documentation](modeling_biogpt.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Seque...

[View in documentation](modeling_biogpt.py_docs.md)

### `BioGpt`

Occurrences: 1

Context: ...)   @auto_docstring(     custom_intro="""     The BioGpt Model transformer with a sequence classification ...

[View in documentation](modeling_biogpt.py_docs.md)

### `BioGptAttention`

Occurrences: 2

Context: ...s()      return attn_output, attn_weights   class BioGptAttention(nn.Module):     """Multi-headed attention from 'A...

[View in documentation](modeling_biogpt.py_docs.md)

### `BioGptConfig`

Occurrences: 6

Context: ...string, logging from .configuration_biogpt import BioGptConfig   logger = logging.get_logger(__name__)   class B...

[View in documentation](modeling_biogpt.py_docs.md)

### `BioGptDecoderLayer`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class BioGptDecoderLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_biogpt.py_docs.md)

### `BioGptForCausalLM`

Occurrences: 2

Context: ... head on top for CLM fine-tuning.     """ ) class BioGptForCausalLM(BioGptPreTrainedModel, GenerationMixin):     _tie...

[View in documentation](modeling_biogpt.py_docs.md)

### `BioGptForSequenceClassification`

Occurrences: 3

Context: ...classification head on top (linear layer).      [`BioGptForSequenceClassification`] uses the last token in order to do the classifi...

[View in documentation](modeling_biogpt.py_docs.md)

### `BioGptForTokenClassification`

Occurrences: 2

Context: ...oss_attentions,         )   @auto_docstring class BioGptForTokenClassification(BioGptPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_biogpt.py_docs.md)

### `BioGptLearnedPositionalEmbedding`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class BioGptLearnedPositionalEmbedding(nn.Embedding):     """     This module learns pos...

[View in documentation](modeling_biogpt.py_docs.md)

### `BioGptModel`

Occurrences: 5

Context: ..._compile_fullgraph = True   @auto_docstring class BioGptModel(BioGptPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_biogpt.py_docs.md)

### `BioGptPreTrainedModel`

Occurrences: 6

Context: ...)          return outputs   @auto_docstring class BioGptPreTrainedModel(PreTrainedModel):     config: BioGptConfig     ba...

[View in documentation](modeling_biogpt.py_docs.md)

### `BioGptScaledWordEmbedding`

Occurrences: 2

Context: ...per().forward(position_ids + self.offset)   class BioGptScaledWordEmbedding(nn.Embedding):     """     This module overrides ...

[View in documentation](modeling_biogpt.py_docs.md)

### `Cache`

Occurrences: 8

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_biogpt.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...License.  import math from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_biogpt.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 3

Context: ....nn as nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations import ACT2FN from ...

[View in documentation](modeling_biogpt.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_biogpt.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 3

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_biogpt.py_docs.md)

### `FlashAttentionKwargs`

Occurrences: 2

Context: ...ask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_biogpt.py_docs.md)

### `FloatTensor`

Occurrences: 13

Context: ... Unpack[TransformersKwargs],     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modeling_biogpt.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...masking_utils import create_causal_mask f...

[View in documentation](modeling_biogpt.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_biogpt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2022 The HuggingFace Team and Microsoft Research AI4Science All rights...

[View in documentation](modeling_biogpt.py_docs.md)

### `LayerDrop`

Occurrences: 1

Context: ...ayer in enumerate(self.layers):             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modeling_biogpt.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...n_dropout          self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)          self.fc1 = nn.Linear(sel...

[View in documentation](modeling_biogpt.py_docs.md)

### `LongTensor`

Occurrences: 19

Context: ...ward(         self,         attention_mask: torch.LongTensor,         past_key_values_length: int = 0,        ...

[View in documentation](modeling_biogpt.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...ddings, self.embed_dim)          self.layers = nn.ModuleList([BioGptDecoderLayer(config, layer_idx=i) for i in...

[View in documentation](modeling_biogpt.py_docs.md)

### `Optional`

Occurrences: 65

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch import torch.nn as nn from t...

[View in documentation](modeling_biogpt.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_biogpt.py_docs.md)

### `SequenceClassifierOutputWithPast`

Occurrences: 3

Context: ...tions,     CausalLMOutputWithCrossAttentions,     SequenceClassifierOutputWithPast,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_biogpt.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ntions,     SequenceClassifierOutputWithPast,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_biogpt.py_docs.md)

### `TransformersKwargs`

Occurrences: 5

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, logging from .configuration_biog...

[View in documentation](modeling_biogpt.py_docs.md)

### `Unpack`

Occurrences: 6

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_biogpt.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...* num_heads) != self.embed_dim:             raise ValueError(                 f"embed_dim must be divisible by...

[View in documentation](modeling_biogpt.py_docs.md)

### `__init__`

Occurrences: 16

Context: ...ings up to a fixed maximum size.     """      def __init__(self, num_embeddings: int, embedding_dim: int):  ...

[View in documentation](modeling_biogpt.py_docs.md)

### `activation_dropout`

Occurrences: 3

Context: ...ation_fn = ACT2FN[config.hidden_act]         self.activation_dropout = config.activation_dropout          self.self_at...

[View in documentation](modeling_biogpt.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...dropout = config.hidden_dropout_prob         self.activation_fn = ACT2FN[config.hidden_act]         self.activati...

[View in documentation](modeling_biogpt.py_docs.md)

### `active_labels`

Occurrences: 2

Context: ... logits.view(-1, self.num_labels)                 active_labels = torch.where(                     active_loss, l...

[View in documentation](modeling_biogpt.py_docs.md)

### `active_logits`

Occurrences: 2

Context: ...ss = attention_mask.view(-1) == 1                 active_logits = logits.view(-1, self.num_labels)               ...

[View in documentation](modeling_biogpt.py_docs.md)

### `active_loss`

Occurrences: 2

Context: ...   if attention_mask is not None:                 active_loss = attention_mask.view(-1) == 1                 ac...

[View in documentation](modeling_biogpt.py_docs.md)

### `all_cross_attentions`

Occurrences: 3

Context: ...attns = () if output_attentions else None         all_cross_attentions = None          for idx, decoder_layer in enumera...

[View in documentation](modeling_biogpt.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...     )                 use_cache = False          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_biogpt.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modeling_biogpt.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...values.is_updated[self.layer_idx] = True          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_biogpt.py_docs.md)

### `attention_mask`

Occurrences: 34

Context: ...ding_dim)      def forward(         self,         attention_mask: torch.LongTensor,         past_key_values_length...

[View in documentation](modeling_biogpt.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...g.num_attention_heads,             dropout=config.attention_probs_dropout_prob,             is_decoder=True,             is_caus...

[View in documentation](modeling_biogpt.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_biogpt.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_biogpt.py_docs.md)

### `auto_docstring`

Occurrences: 10

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, logging from .configuration_biogpt import BioGpt...

[View in documentation](modeling_biogpt.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: BioGptConfig     base_model_prefix = "biogpt"     supports_gradient_checkpointing = ...

[View in documentation](modeling_biogpt.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...alues = DynamicCache(config=self.config)          batch_size, seq_length = inputs_embeds.size()[:-1]         p...

[View in documentation](modeling_biogpt.py_docs.md)

### `cache`

Occurrences: 4

Context: ...can subsequently re-use all key/value_states from cache                     curr_past_key_values = past_k...

[View in documentation](modeling_biogpt.py_docs.md)

### `cache_position`

Occurrences: 26

Context: ...         output_attentions: bool = False,         cache_position: Optional[torch.Tensor] = None,         # TODO: w...

[View in documentation](modeling_biogpt.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...SELoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_biogpt.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...       self_attn_cache = past_key_values          causal_mask = create_causal_mask(             config=self.con...

[View in documentation](modeling_biogpt.py_docs.md)

### `classifier_dropout`

Occurrences: 6

Context: ...= BioGptModel(config)         if hasattr(config, "classifier_dropout") and config.classifier_dropout is not None:     ...

[View in documentation](modeling_biogpt.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_biogpt.py_docs.md)

### `configuration_biogpt`

Occurrences: 1

Context: ...TransformersKwargs, auto_docstring, logging from .configuration_biogpt import BioGptConfig   logger = logging.get_logger...

[View in documentation](modeling_biogpt.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_flash_attention_utils import Fla...

[View in documentation](modeling_biogpt.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_biogpt.py_docs.md)

### `cross_attentions`

Occurrences: 4

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_states = curr_past_key_values.lay...

[View in documentation](modeling_biogpt.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...l key/value_states from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_biogpt.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = key_value_states if is_cross_attention else hid...

[View in documentation](modeling_biogpt.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ross_attentions,         )   @auto_docstring(     custom_intro="""     BioGPT Model with a `language modeling` h...

[View in documentation](modeling_biogpt.py_docs.md)

### `decoder_input_ids`

Occurrences: 2

Context: ...        raise ValueError("You cannot specify both decoder_input_ids and decoder_inputs_embeds at the same time")     ...

[View in documentation](modeling_biogpt.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 2

Context: ...or("You cannot specify both decoder_input_ids and decoder_inputs_embeds at the same time")         elif input_ids is not ...

[View in documentation](modeling_biogpt.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...    all_cross_attentions = None          for idx, decoder_layer in enumerate(self.layers):             # add Laye...

[View in documentation](modeling_biogpt.py_docs.md)

### `dropout_probability`

Occurrences: 2

Context: ...s,)             if self.training:                 dropout_probability = torch.rand([])                 if dropout_proba...

[View in documentation](modeling_biogpt.py_docs.md)

### `eager_attention_forward`

Occurrences: 2

Context: ...per().forward(input_ids) * self.embed_scale   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_biogpt.py_docs.md)

### `embed_dim`

Occurrences: 28

Context: ...paper"""      def __init__(         self,         embed_dim: int,         num_heads: int,         dropout: fl...

[View in documentation](modeling_biogpt.py_docs.md)

### `embed_positions`

Occurrences: 2

Context: ...x, embed_scale=embed_scale         )         self.embed_positions = BioGptLearnedPositionalEmbedding(config.max_pos...

[View in documentation](modeling_biogpt.py_docs.md)

### `embed_scale`

Occurrences: 7

Context: ...dings: int, embedding_dim: int, padding_idx: int, embed_scale: Optional[float] = 1.0):         super().__init__...

[View in documentation](modeling_biogpt.py_docs.md)

### `embed_tokens`

Occurrences: 5

Context: ... if config.scale_embedding else 1.0          self.embed_tokens = BioGptScaledWordEmbedding(             config.v...

[View in documentation](modeling_biogpt.py_docs.md)

### `embedding_dim`

Occurrences: 4

Context: ... """      def __init__(self, num_embeddings: int, embedding_dim: int):         # BIOGPT is set up so that if padd...

[View in documentation](modeling_biogpt.py_docs.md)

### `final_layer_norm`

Occurrences: 2

Context: ...g.intermediate_size, self.embed_dim)         self.final_layer_norm = nn.LayerNorm(self.embed_dim)      def forward( ...

[View in documentation](modeling_biogpt.py_docs.md)

### `forward`

Occurrences: 12

Context: ...embeddings + self.offset, embedding_dim)      def forward(         self,         attention_mask: torch.Long...

[View in documentation](modeling_biogpt.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ransformer_outputs.attentions,         )      def get_input_embeddings(self):         return self.biogpt.embed_tokens   ...

[View in documentation](modeling_biogpt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion_biogpt import BioGptConfig   logger = logging.get_logger(__name__)   class BioGptLearnedPositionalEmbeddin...

[View in documentation](modeling_biogpt.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.output_projection     ...

[View in documentation](modeling_biogpt.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modeling_biogpt.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...norm = nn.LayerNorm(self.embed_dim)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_biogpt.py_docs.md)

### `head_dim`

Occurrences: 5

Context: ...heads         self.dropout = dropout         self.head_dim = embed_dim // num_heads         self.config = co...

[View in documentation](modeling_biogpt.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...t_prob         self.activation_fn = ACT2FN[config.hidden_act]         self.activation_dropout = config.activat...

[View in documentation](modeling_biogpt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...ayer_idx,         )         self.dropout = config.hidden_dropout_prob         self.activation_fn = ACT2FN[config.hidden...

[View in documentation](modeling_biogpt.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ...uper().__init__()         self.embed_dim = config.hidden_size          self.self_attn = BioGptAttention(       ...

[View in documentation](modeling_biogpt.py_docs.md)

### `hidden_states`

Occurrences: 58

Context: ...ias=bias)      def forward(         self,         hidden_states: torch.Tensor,         key_value_states: Optional...

[View in documentation](modeling_biogpt.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...tive_loss, labels.view(-1), torch.tensor(loss_fct.ignore_index).type_as(labels)                 )               ...

[View in documentation](modeling_biogpt.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modeling_biogpt.py_docs.md)

### `input_ids`

Occurrences: 21

Context: ....embed_scale = embed_scale      def forward(self, input_ids: torch.Tensor):         return super().forward(in...

[View in documentation](modeling_biogpt.py_docs.md)

### `input_ids_shape`

Occurrences: 1

Context: ...onal[torch.LongTensor] = None,     ):         """`input_ids_shape` is expected to be [bsz x seqlen]."""          if...

[View in documentation](modeling_biogpt.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...t None:             input = input_ids             input_shape = input.shape             input_ids = input_ids.v...

[View in documentation](modeling_biogpt.py_docs.md)

### `inputs_embeds`

Occurrences: 26

Context: ...mask: Optional[torch.FloatTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_biogpt.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.intermediate_size)         self.fc2 = nn.Linear(config.intermediate...

[View in documentation](modeling_biogpt.py_docs.md)

### `is_causal`

Occurrences: 4

Context: ... bool = False,         bias: bool = True,         is_causal: bool = False,         config: Optional[BioGptCon...

[View in documentation](modeling_biogpt.py_docs.md)

### `is_cross_attention`

Occurrences: 7

Context: ...attention layer         # for the decoder         is_cross_attention = key_value_states is not None          # determi...

[View in documentation](modeling_biogpt.py_docs.md)

### `is_decoder`

Occurrences: 5

Context: ...heads: int,         dropout: float = 0.0,         is_decoder: bool = False,         bias: bool = True,        ...

[View in documentation](modeling_biogpt.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...es).view(*q_input_shape).transpose(1, 2)          is_updated = False         if past_key_values is not None:  ...

[View in documentation](modeling_biogpt.py_docs.md)

### `k_proj`

Occurrences: 2

Context: ...creating this class."             )          self.k_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_biogpt.py_docs.md)

### `key_states`

Occurrences: 7

Context: ...        # reuse k,v, cross_attentions             key_states = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_biogpt.py_docs.md)

### `key_value_states`

Occurrences: 5

Context: ...elf,         hidden_states: torch.Tensor,         key_value_states: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modeling_biogpt.py_docs.md)

### `kv_input_shape`

Occurrences: 3

Context: ...shape = (bsz, tgt_len, -1, self.head_dim)         kv_input_shape = (bsz, src_len, -1, self.head_dim)          # ge...

[View in documentation](modeling_biogpt.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_biogpt.py_docs.md)

### `layer_idx`

Occurrences: 15

Context: ...   config: Optional[BioGptConfig] = None,         layer_idx: Optional[int] = None,     ):         super().__i...

[View in documentation](modeling_biogpt.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...in range(config.num_hidden_layers)])         self.layer_norm = nn.LayerNorm(self.embed_dim)          self.grad...

[View in documentation](modeling_biogpt.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...erdrop:                     continue              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modeling_biogpt.py_docs.md)

### `logits_to_keep`

Occurrences: 8

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_biogpt.py_docs.md)

### `loss_fct`

Occurrences: 11

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             # Only keep acti...

[View in documentation](modeling_biogpt.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_biogpt.py_docs.md)

### `mask_seq_length`

Occurrences: 2

Context: ...e calculated via length of past cache             mask_seq_length = past_key_values_length + seq_length            ...

[View in documentation](modeling_biogpt.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_flash_...

[View in documentation](modeling_biogpt.py_docs.md)

### `math`

Occurrences: 2

Context: ...ions and # limitations under the License.  import math from collections.abc import Callable from typing ...

[View in documentation](modeling_biogpt.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...sitions = BioGptLearnedPositionalEmbedding(config.max_position_embeddings, self.embed_dim)          self.layers = nn.Module...

[View in documentation](modeling_biogpt.py_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_flash_attention_utils import FlashAttentionKwargs from ...modeling_laye...

[View in documentation](modeling_biogpt.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...tention_utils import FlashAttentionKwargs from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_biogpt.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modeling_biogpt.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...putWithPast,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_biogpt.py_docs.md)

### `modular_biogpt`

Occurrences: 2

Context: ...lly generated from src/transformers/models/biogpt/modular_biogpt.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_biogpt.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_biogpt.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...t_projection      def set_output_embeddings(self, new_embeddings):         self.output_projection = new_embeddings...

[View in documentation](modeling_biogpt.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ..._dim=self.embed_dim,             num_heads=config.num_attention_heads,             dropout=config.attention_probs_dropo...

[View in documentation](modeling_biogpt.py_docs.md)

### `num_embeddings`

Occurrences: 5

Context: ...xed maximum size.     """      def __init__(self, num_embeddings: int, embedding_dim: int):         # BIOGPT is se...

[View in documentation](modeling_biogpt.py_docs.md)

### `num_heads`

Occurrences: 9

Context: ...__(         self,         embed_dim: int,         num_heads: int,         dropout: float = 0.0,         is_de...

[View in documentation](modeling_biogpt.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...rLayer(config, layer_idx=i) for i in range(config.num_hidden_layers)])         self.layer_norm = nn.LayerNorm(self.em...

[View in documentation](modeling_biogpt.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels          self.biogpt = BioGpt...

[View in documentation](modeling_biogpt.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.out_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_biogpt.py_docs.md)

### `output_attentions`

Occurrences: 26

Context: ...tion_mask: Optional[torch.Tensor] = None,         output_attentions: bool = False,         cache_position: Optional[t...

[View in documentation](modeling_biogpt.py_docs.md)

### `output_hidden_states`

Occurrences: 17

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_biogpt.py_docs.md)

### `output_projection`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"output_projection.weight": "biogpt.embed_tokens.weight"}      def _...

[View in documentation](modeling_biogpt.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...fig.hidden_size         self.padding_idx = config.pad_token_id         embed_scale = math.sqrt(config.hidden_siz...

[View in documentation](modeling_biogpt.py_docs.md)

### `padding_idx`

Occurrences: 5

Context: ..._dim: int):         # BIOGPT is set up so that if padding_idx is specified then offset the embedding ids by 2  ...

[View in documentation](modeling_biogpt.py_docs.md)

### `past_key_values`

Occurrences: 43

Context: ...ue_states: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_biogpt.py_docs.md)

### `past_key_values_length`

Occurrences: 9

Context: ...        attention_mask: torch.LongTensor,         past_key_values_length: int = 0,         position_ids: Optional[torch.Lo...

[View in documentation](modeling_biogpt.py_docs.md)

### `past_seen_tokens`

Occurrences: 1

Context: ..._mask - 1).long()             # cut positions if `past_seen_tokens` is > 0             position_ids = position_ids[:...

[View in documentation](modeling_biogpt.py_docs.md)

### `pooled_logits`

Occurrences: 7

Context: ...with `inputs_embeds.`"                 )          pooled_logits = logits[torch.arange(batch_size, device=logits.d...

[View in documentation](modeling_biogpt.py_docs.md)

### `position_ids`

Occurrences: 32

Context: ...         past_key_values_length: int = 0,         position_ids: Optional[torch.LongTensor] = None,     ):       ...

[View in documentation](modeling_biogpt.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modeling_biogpt.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_biogpt.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modeling_biogpt.py_docs.md)

### `q_input_shape`

Occurrences: 2

Context: ...pe[1] if is_cross_attention else tgt_len          q_input_shape = (bsz, tgt_len, -1, self.head_dim)         kv_in...

[View in documentation](modeling_biogpt.py_docs.md)

### `q_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.q_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_biogpt.py_docs.md)

### `query_states`

Occurrences: 2

Context: ... self.head_dim)          # get query proj         query_states = self.q_proj(hidden_states).view(*q_input_shape)...

[View in documentation](modeling_biogpt.py_docs.md)

### `return_dict`

Occurrences: 26

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_biogpt.py_docs.md)

### `scale_embedding`

Occurrences: 1

Context: ...d_scale = math.sqrt(config.hidden_size) if config.scale_embedding else 1.0          self.embed_tokens = BioGptScale...

[View in documentation](modeling_biogpt.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_biogpt.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...self.embed_dim = config.hidden_size          self.self_attn = BioGptAttention(             embed_dim=self.emb...

[View in documentation](modeling_biogpt.py_docs.md)

### `self_attn_cache`

Occurrences: 2

Context: ...seq_length, device=inputs_embeds.device)          self_attn_cache = past_key_values          causal_mask = create_c...

[View in documentation](modeling_biogpt.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...dropout = config.activation_dropout          self.self_attn_layer_norm = nn.LayerNorm(self.embed_dim)          self.fc1 ...

[View in documentation](modeling_biogpt.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modeling_biogpt.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...oatTensor`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.F...

[View in documentation](modeling_biogpt.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...micCache(config=self.config)          batch_size, seq_length = inputs_embeds.size()[:-1]         past_key_valu...

[View in documentation](modeling_biogpt.py_docs.md)

### `sequence_length`

Occurrences: 8

Context: ...    cache_position (`torch.LongTensor` of shape `(sequence_length)`, *optional*):                 Indices depicting...

[View in documentation](modeling_biogpt.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...         return self.biogpt.embed_tokens      def set_input_embeddings(self, value):         self.biogpt.embed_tokens = ...

[View in documentation](modeling_biogpt.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...):         return self.output_projection      def set_output_embeddings(self, new_embeddings):         self.output_projec...

[View in documentation](modeling_biogpt.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_biogpt.py_docs.md)

### `slice_indices`

Occurrences: 4

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_biogpt.py_docs.md)

### `src_len`

Occurrences: 3

Context: ...  bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_value_states.shape[1] if is_cross_attention...

[View in documentation](modeling_biogpt.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...BioGptConfig     base_model_prefix = "biogpt"     supports_gradient_checkpointing = True     _supports_flash_attn = True     _suppo...

[View in documentation](modeling_biogpt.py_docs.md)

### `tgt_len`

Occurrences: 5

Context: ...ne          # determine input shapes         bsz, tgt_len = hidden_states.shape[:-1]         src_len = key_...

[View in documentation](modeling_biogpt.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...t_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modeling_biogpt.py_docs.md)

### `torch`

Occurrences: 69

Context: ...llable from typing import Optional, Union  import torch import torch.nn as nn from torch.nn import BCEWit...

[View in documentation](modeling_biogpt.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...yping import Optional, Union  import torch import torch.nn as nn from torch.nn import BCEWithLogitsLoss, Cro...

[View in documentation](modeling_biogpt.py_docs.md)

### `transformer_outputs`

Occurrences: 11

Context: ...ot None else self.config.use_return_dict          transformer_outputs = self.biogpt(             input_ids,            ...

[View in documentation](modeling_biogpt.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...els.view(-1), torch.tensor(loss_fct.ignore_index).type_as(labels)                 )                 loss = ...

[View in documentation](modeling_biogpt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_biogpt.py_docs.md)

### `use_cache`

Occurrences: 27

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = True,         position_ids: Opt...

[View in documentation](modeling_biogpt.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # retrieve input_ids and inputs_embeds  ...

[View in documentation](modeling_biogpt.py_docs.md)

### `v_proj`

Occurrences: 2

Context: ...ear(embed_dim, embed_dim, bias=bias)         self.v_proj = nn.Linear(embed_dim, embed_dim, bias=bias)     ...

[View in documentation](modeling_biogpt.py_docs.md)

### `value_states`

Occurrences: 9

Context: ... generated id, we can subsequently re-use all key/value_states from cache                     curr_past_key_valu...

[View in documentation](modeling_biogpt.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...s = BioGptScaledWordEmbedding(             config.vocab_size, self.embed_dim, self.padding_idx, embed_scale=em...

[View in documentation](modeling_biogpt.py_docs.md)

### `warning_once`

Occurrences: 4

Context: ...x is None and self.is_decoder:             logger.warning_once(                 f"Instantiating a decoder {self....

[View in documentation](modeling_biogpt.py_docs.md)

