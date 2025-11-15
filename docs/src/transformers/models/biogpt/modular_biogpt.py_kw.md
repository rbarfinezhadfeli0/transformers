# Keywords: modular_biogpt.py

**File**: `src/transformers/models/biogpt/modular_biogpt.py`
**Keywords extracted**: 158

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...sEntropyLoss, MSELoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache fr...

[View in documentation](modular_biogpt.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ... torch import torch.nn as nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations i...

[View in documentation](modular_biogpt.py_docs.md)

### `BartAttention`

Occurrences: 2

Context: ... logger, ) from ..bart.modeling_bart import (     BartAttention,     BartDecoderLayer,     BartScaledWordEmbeddin...

[View in documentation](modular_biogpt.py_docs.md)

### `BartDecoderLayer`

Occurrences: 2

Context: ...art.modeling_bart import (     BartAttention,     BartDecoderLayer,     BartScaledWordEmbedding, ) from ..opt.modeli...

[View in documentation](modular_biogpt.py_docs.md)

### `BartScaledWordEmbedding`

Occurrences: 2

Context: ...rt (     BartAttention,     BartDecoderLayer,     BartScaledWordEmbedding, ) from ..opt.modeling_opt import OPTLearnedPosit...

[View in documentation](modular_biogpt.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...causal_mask from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Seque...

[View in documentation](modular_biogpt.py_docs.md)

### `BioGpt`

Occurrences: 1

Context: ...)   @auto_docstring(     custom_intro="""     The BioGpt Model transformer with a sequence classification ...

[View in documentation](modular_biogpt.py_docs.md)

### `BioGptAttention`

Occurrences: 2

Context: ...edding(BartScaledWordEmbedding):     pass   class BioGptAttention(BartAttention):     pass   class BioGptDecoderLay...

[View in documentation](modular_biogpt.py_docs.md)

### `BioGptConfig`

Occurrences: 5

Context: ...tionalEmbedding from .configuration_biogpt import BioGptConfig   class BioGptLearnedPositionalEmbedding(OPTLearn...

[View in documentation](modular_biogpt.py_docs.md)

### `BioGptDecoderLayer`

Occurrences: 2

Context: ... BioGptAttention(BartAttention):     pass   class BioGptDecoderLayer(BartDecoderLayer):     def __init__(self, config:...

[View in documentation](modular_biogpt.py_docs.md)

### `BioGptForCausalLM`

Occurrences: 2

Context: ... head on top for CLM fine-tuning.     """ ) class BioGptForCausalLM(BioGptPreTrainedModel, GenerationMixin):     _tie...

[View in documentation](modular_biogpt.py_docs.md)

### `BioGptForSequenceClassification`

Occurrences: 3

Context: ...classification head on top (linear layer).      [`BioGptForSequenceClassification`] uses the last token in order to do the classifi...

[View in documentation](modular_biogpt.py_docs.md)

### `BioGptForTokenClassification`

Occurrences: 2

Context: ...oss_attentions,         )   @auto_docstring class BioGptForTokenClassification(BioGptPreTrainedModel):     def __init__(self, co...

[View in documentation](modular_biogpt.py_docs.md)

### `BioGptLearnedPositionalEmbedding`

Occurrences: 2

Context: ....configuration_biogpt import BioGptConfig   class BioGptLearnedPositionalEmbedding(OPTLearnedPositionalEmbedding):     def forward( ...

[View in documentation](modular_biogpt.py_docs.md)

### `BioGptModel`

Occurrences: 5

Context: ..._compile_fullgraph = True   @auto_docstring class BioGptModel(BioGptPreTrainedModel):     def __init__(self, co...

[View in documentation](modular_biogpt.py_docs.md)

### `BioGptPreTrainedModel`

Occurrences: 6

Context: ...)          return outputs   @auto_docstring class BioGptPreTrainedModel(PreTrainedModel):     config: BioGptConfig     ba...

[View in documentation](modular_biogpt.py_docs.md)

### `BioGptScaledWordEmbedding`

Occurrences: 2

Context: ...sk, past_key_values_length, position_ids)   class BioGptScaledWordEmbedding(BartScaledWordEmbedding):     pass   class BioGpt...

[View in documentation](modular_biogpt.py_docs.md)

### `Cache`

Occurrences: 7

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modular_biogpt.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 3

Context: ....nn as nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations import ACT2FN from ...

[View in documentation](modular_biogpt.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modular_biogpt.py_docs.md)

### `FloatTensor`

Occurrences: 13

Context: ... Unpack[TransformersKwargs],     ) -> tuple[torch.FloatTensor, Optional[tuple[torch.FloatTensor, torch.FloatTen...

[View in documentation](modular_biogpt.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...masking_utils import create_causal_mask f...

[View in documentation](modular_biogpt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Team and Microsoft Research AI4Science All rights...

[View in documentation](modular_biogpt.py_docs.md)

### `LayerDrop`

Occurrences: 1

Context: ...ayer in enumerate(self.layers):             # add LayerDrop (see https://huggingface.co/papers/1909.11556 for...

[View in documentation](modular_biogpt.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...num_hidden_layers)])         self.layer_norm = nn.LayerNorm(self.embed_dim)          self.gradient_checkpoint...

[View in documentation](modular_biogpt.py_docs.md)

### `LongTensor`

Occurrences: 19

Context: ...ward(         self,         attention_mask: torch.LongTensor,         past_key_values_length: int = 0,        ...

[View in documentation](modular_biogpt.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...ddings, self.embed_dim)          self.layers = nn.ModuleList([BioGptDecoderLayer(config, layer_idx=i) for i in...

[View in documentation](modular_biogpt.py_docs.md)

### `OPTLearnedPositionalEmbedding`

Occurrences: 2

Context: ...edWordEmbedding, ) from ..opt.modeling_opt import OPTLearnedPositionalEmbedding from .configuration_biogpt import BioGptConfig   ...

[View in documentation](modular_biogpt.py_docs.md)

### `Optional`

Occurrences: 54

Context: ... BioGPT model."""  import math from typing import Optional, Union  import torch import torch.nn as nn from t...

[View in documentation](modular_biogpt.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_biogpt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch BioGPT model."""  import math from typing import ...

[View in documentation](modular_biogpt.py_docs.md)

### `SequenceClassifierOutputWithPast`

Occurrences: 3

Context: ...tions,     CausalLMOutputWithCrossAttentions,     SequenceClassifierOutputWithPast,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modular_biogpt.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ntions,     SequenceClassifierOutputWithPast,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modular_biogpt.py_docs.md)

### `TransformersKwargs`

Occurrences: 4

Context: ...ng_utils import Unpack from ...utils import (     TransformersKwargs,     auto_docstring,     logger, ) from ..bart.mo...

[View in documentation](modular_biogpt.py_docs.md)

### `Unpack`

Occurrences: 4

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import (     TransformersKwargs,   ...

[View in documentation](modular_biogpt.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You cannot specify both decoder_input_ids and de...

[View in documentation](modular_biogpt.py_docs.md)

### `__init__`

Occurrences: 10

Context: ...ass BioGptDecoderLayer(BartDecoderLayer):     def __init__(self, config: BioGptConfig, layer_idx: Optional[i...

[View in documentation](modular_biogpt.py_docs.md)

### `activation_dropout`

Occurrences: 1

Context: ...tes = nn.functional.dropout(hidden_states, p=self.activation_dropout, training=self.training)         hidden_states = ...

[View in documentation](modular_biogpt.py_docs.md)

### `activation_fn`

Occurrences: 2

Context: ...dropout = config.hidden_dropout_prob         self.activation_fn = ACT2FN[config.hidden_act]          self.fc1 = n...

[View in documentation](modular_biogpt.py_docs.md)

### `active_labels`

Occurrences: 2

Context: ... logits.view(-1, self.num_labels)                 active_labels = torch.where(                     active_loss, l...

[View in documentation](modular_biogpt.py_docs.md)

### `active_logits`

Occurrences: 2

Context: ...ss = attention_mask.view(-1) == 1                 active_logits = logits.view(-1, self.num_labels)               ...

[View in documentation](modular_biogpt.py_docs.md)

### `active_loss`

Occurrences: 2

Context: ...   if attention_mask is not None:                 active_loss = attention_mask.view(-1) == 1                 ac...

[View in documentation](modular_biogpt.py_docs.md)

### `all_cross_attentions`

Occurrences: 3

Context: ...attns = () if output_attentions else None         all_cross_attentions = None          for idx, decoder_layer in enumera...

[View in documentation](modular_biogpt.py_docs.md)

### `all_hidden_states`

Occurrences: 5

Context: ...     )                 use_cache = False          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modular_biogpt.py_docs.md)

### `all_self_attns`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attns = () if output_attentions else None         all_c...

[View in documentation](modular_biogpt.py_docs.md)

### `attention_mask`

Occurrences: 26

Context: ...mbedding):     def forward(         self,         attention_mask: torch.LongTensor,         past_key_values_length...

[View in documentation](modular_biogpt.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...g.num_attention_heads,             dropout=config.attention_probs_dropout_prob,             is_decoder=True,             is_caus...

[View in documentation](modular_biogpt.py_docs.md)

### `auto_docstring`

Occurrences: 10

Context: ...rom ...utils import (     TransformersKwargs,     auto_docstring,     logger, ) from ..bart.modeling_bart import (...

[View in documentation](modular_biogpt.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: BioGptConfig     base_model_prefix = "biogpt"     supports_gradient_checkpointing = ...

[View in documentation](modular_biogpt.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ...alues = DynamicCache(config=self.config)          batch_size, seq_length = inputs_embeds.size()[:-1]         p...

[View in documentation](modular_biogpt.py_docs.md)

### `cache_position`

Occurrences: 21

Context: ...n_ids: Optional[torch.LongTensor] = None,         cache_position: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modular_biogpt.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...SELoss  from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modular_biogpt.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...       self_attn_cache = past_key_values          causal_mask = create_causal_mask(             config=self.con...

[View in documentation](modular_biogpt.py_docs.md)

### `classifier_dropout`

Occurrences: 6

Context: ...= BioGptModel(config)         if hasattr(config, "classifier_dropout") and config.classifier_dropout is not None:     ...

[View in documentation](modular_biogpt.py_docs.md)

### `configuration_biogpt`

Occurrences: 1

Context: ...ng_opt import OPTLearnedPositionalEmbedding from .configuration_biogpt import BioGptConfig   class BioGptLearnedPosition...

[View in documentation](modular_biogpt.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: ...port GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modular_biogpt.py_docs.md)

### `cross_attentions`

Occurrences: 3

Context: ...           attentions=all_self_attns,             cross_attentions=all_cross_attentions,         )   @auto_docstring...

[View in documentation](modular_biogpt.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ross_attentions,         )   @auto_docstring(     custom_intro="""     BioGPT Model with a `language modeling` h...

[View in documentation](modular_biogpt.py_docs.md)

### `decoder_input_ids`

Occurrences: 2

Context: ...        raise ValueError("You cannot specify both decoder_input_ids and decoder_inputs_embeds at the same time")     ...

[View in documentation](modular_biogpt.py_docs.md)

### `decoder_inputs_embeds`

Occurrences: 2

Context: ...or("You cannot specify both decoder_input_ids and decoder_inputs_embeds at the same time")         elif input_ids is not ...

[View in documentation](modular_biogpt.py_docs.md)

### `decoder_layer`

Occurrences: 2

Context: ...    all_cross_attentions = None          for idx, decoder_layer in enumerate(self.layers):             # add Laye...

[View in documentation](modular_biogpt.py_docs.md)

### `dropout_probability`

Occurrences: 2

Context: ...s,)             if self.training:                 dropout_probability = torch.rand([])                 if dropout_proba...

[View in documentation](modular_biogpt.py_docs.md)

### `embed_dim`

Occurrences: 10

Context: ...e):         super().__init__(config)         self.embed_dim = config.hidden_size          self.self_attn = Bi...

[View in documentation](modular_biogpt.py_docs.md)

### `embed_positions`

Occurrences: 2

Context: ...x, embed_scale=embed_scale         )         self.embed_positions = BioGptLearnedPositionalEmbedding(config.max_pos...

[View in documentation](modular_biogpt.py_docs.md)

### `embed_scale`

Occurrences: 3

Context: ...   self.padding_idx = config.pad_token_id         embed_scale = math.sqrt(config.hidden_size) if config.scale_e...

[View in documentation](modular_biogpt.py_docs.md)

### `embed_tokens`

Occurrences: 5

Context: ... if config.scale_embedding else 1.0          self.embed_tokens = BioGptScaledWordEmbedding(             config.v...

[View in documentation](modular_biogpt.py_docs.md)

### `encoder_attn`

Occurrences: 1

Context: ...ermediate_size, self.embed_dim)          del self.encoder_attn         del self.encoder_attn_layer_norm      def...

[View in documentation](modular_biogpt.py_docs.md)

### `encoder_attn_layer_norm`

Occurrences: 1

Context: ...)          del self.encoder_attn         del self.encoder_attn_layer_norm      def forward(         self,         hidden_st...

[View in documentation](modular_biogpt.py_docs.md)

### `final_layer_norm`

Occurrences: 1

Context: ...dual = hidden_states         hidden_states = self.final_layer_norm(hidden_states)         hidden_states = self.fc1(h...

[View in documentation](modular_biogpt.py_docs.md)

### `forward`

Occurrences: 7

Context: ...Embedding(OPTLearnedPositionalEmbedding):     def forward(         self,         attention_mask: torch.Long...

[View in documentation](modular_biogpt.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ransformer_outputs.attentions,         )      def get_input_embeddings(self):         return self.biogpt.embed_tokens   ...

[View in documentation](modular_biogpt.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.output_projection     ...

[View in documentation](modular_biogpt.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modular_biogpt.py_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...norm = nn.LayerNorm(self.embed_dim)          self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modular_biogpt.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...t_prob         self.activation_fn = ACT2FN[config.hidden_act]          self.fc1 = nn.Linear(self.embed_dim, co...

[View in documentation](modular_biogpt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...ayer_idx,         )         self.dropout = config.hidden_dropout_prob         self.activation_fn = ACT2FN[config.hidden...

[View in documentation](modular_biogpt.py_docs.md)

### `hidden_size`

Occurrences: 6

Context: ....__init__(config)         self.embed_dim = config.hidden_size          self.self_attn = BioGptAttention(       ...

[View in documentation](modular_biogpt.py_docs.md)

### `hidden_states`

Occurrences: 54

Context: ...ayer_norm      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modular_biogpt.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...tive_loss, labels.view(-1), torch.tensor(loss_fct.ignore_index).type_as(labels)                 )               ...

[View in documentation](modular_biogpt.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=inputs_embeds,             attention_mask=attenti...

[View in documentation](modular_biogpt.py_docs.md)

### `input_ids`

Occurrences: 19

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_biogpt.py_docs.md)

### `input_ids_shape`

Occurrences: 1

Context: ...onal[torch.LongTensor] = None,     ):         """`input_ids_shape` is expected to be [bsz x seqlen]."""         sup...

[View in documentation](modular_biogpt.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...t None:             input = input_ids             input_shape = input.shape             input_ids = input_ids.v...

[View in documentation](modular_biogpt.py_docs.md)

### `inputs_embeds`

Occurrences: 26

Context: ...mask: Optional[torch.FloatTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modular_biogpt.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...      self.fc1 = nn.Linear(self.embed_dim, config.intermediate_size)         self.fc2 = nn.Linear(config.intermediate...

[View in documentation](modular_biogpt.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...ut_prob,             is_decoder=True,             is_causal=True,             config=config,             laye...

[View in documentation](modular_biogpt.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...=config.attention_probs_dropout_prob,             is_decoder=True,             is_causal=True,             con...

[View in documentation](modular_biogpt.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_biogpt.py_docs.md)

### `layer_idx`

Occurrences: 4

Context: ...er):     def __init__(self, config: BioGptConfig, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modular_biogpt.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...in range(config.num_hidden_layers)])         self.layer_norm = nn.LayerNorm(self.embed_dim)          self.grad...

[View in documentation](modular_biogpt.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...erdrop:                     continue              layer_outputs = decoder_layer(                 hidden_states,  ...

[View in documentation](modular_biogpt.py_docs.md)

### `logits_to_keep`

Occurrences: 8

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_biogpt.py_docs.md)

### `loss_fct`

Occurrences: 11

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             # Only keep acti...

[View in documentation](modular_biogpt.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modular_biogpt.py_docs.md)

### `mask_seq_length`

Occurrences: 2

Context: ...e calculated via length of past cache             mask_seq_length = past_key_values_length + seq_length            ...

[View in documentation](modular_biogpt.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_causal_mask from ...modeling_output...

[View in documentation](modular_biogpt.py_docs.md)

### `math`

Occurrences: 2

Context: ... the License. """PyTorch BioGPT model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modular_biogpt.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...sitions = BioGptLearnedPositionalEmbedding(config.max_position_embeddings, self.embed_dim)          self.layers = nn.Module...

[View in documentation](modular_biogpt.py_docs.md)

### `modeling_bart`

Occurrences: 1

Context: ...gs,     auto_docstring,     logger, ) from ..bart.modeling_bart import (     BartAttention,     BartDecoderLayer,...

[View in documentation](modular_biogpt.py_docs.md)

### `modeling_opt`

Occurrences: 1

Context: ...rLayer,     BartScaledWordEmbedding, ) from ..opt.modeling_opt import OPTLearnedPositionalEmbedding from .config...

[View in documentation](modular_biogpt.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: .....masking_utils import create_causal_mask from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modular_biogpt.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...putWithPast,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modular_biogpt.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modular_biogpt.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...t_projection      def set_output_embeddings(self, new_embeddings):         self.output_projection = new_embeddings...

[View in documentation](modular_biogpt.py_docs.md)

### `num_attention_heads`

Occurrences: 1

Context: ..._dim=self.embed_dim,             num_heads=config.num_attention_heads,             dropout=config.attention_probs_dropo...

[View in documentation](modular_biogpt.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...            embed_dim=self.embed_dim,             num_heads=config.num_attention_heads,             dropout=c...

[View in documentation](modular_biogpt.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...rLayer(config, layer_idx=i) for i in range(config.num_hidden_layers)])         self.layer_norm = nn.LayerNorm(self.em...

[View in documentation](modular_biogpt.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels          self.biogpt = BioGpt...

[View in documentation](modular_biogpt.py_docs.md)

### `output_attentions`

Occurrences: 23

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: Optional[bool] = False,         use_cache: Optio...

[View in documentation](modular_biogpt.py_docs.md)

### `output_hidden_states`

Occurrences: 17

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modular_biogpt.py_docs.md)

### `output_projection`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"output_projection.weight": "biogpt.embed_tokens.weight"}      def _...

[View in documentation](modular_biogpt.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...fig.hidden_size         self.padding_idx = config.pad_token_id         embed_scale = math.sqrt(config.hidden_siz...

[View in documentation](modular_biogpt.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ... self.embed_dim = config.hidden_size         self.padding_idx = config.pad_token_id         embed_scale = math....

[View in documentation](modular_biogpt.py_docs.md)

### `past_key_values`

Occurrences: 32

Context: ...tion_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         output_attention...

[View in documentation](modular_biogpt.py_docs.md)

### `past_key_values_length`

Occurrences: 8

Context: ...        attention_mask: torch.LongTensor,         past_key_values_length: int = 0,         position_ids: Optional[torch.Lo...

[View in documentation](modular_biogpt.py_docs.md)

### `past_seen_tokens`

Occurrences: 1

Context: ..._mask - 1).long()             # cut positions if `past_seen_tokens` is > 0             position_ids = position_ids[:...

[View in documentation](modular_biogpt.py_docs.md)

### `pooled_logits`

Occurrences: 7

Context: ...with `inputs_embeds.`"                 )          pooled_logits = logits[torch.arange(batch_size, device=logits.d...

[View in documentation](modular_biogpt.py_docs.md)

### `position_ids`

Occurrences: 26

Context: ...         past_key_values_length: int = 0,         position_ids: Optional[torch.LongTensor] = None,     ):       ...

[View in documentation](modular_biogpt.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      @auto_docstring     def forward(         s...

[View in documentation](modular_biogpt.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modular_biogpt.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import (     Transfor...

[View in documentation](modular_biogpt.py_docs.md)

### `return_dict`

Occurrences: 26

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_biogpt.py_docs.md)

### `scale_embedding`

Occurrences: 1

Context: ...d_scale = math.sqrt(config.hidden_size) if config.scale_embedding else 1.0          self.embed_tokens = BioGptScale...

[View in documentation](modular_biogpt.py_docs.md)

### `self_attn`

Occurrences: 2

Context: ...self.embed_dim = config.hidden_size          self.self_attn = BioGptAttention(             embed_dim=self.emb...

[View in documentation](modular_biogpt.py_docs.md)

### `self_attn_cache`

Occurrences: 2

Context: ...seq_length, device=inputs_embeds.device)          self_attn_cache = past_key_values          causal_mask = create_c...

[View in documentation](modular_biogpt.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 1

Context: ...ual = hidden_states          hidden_states = self.self_attn_layer_norm(hidden_states)          # Self Attention         ...

[View in documentation](modular_biogpt.py_docs.md)

### `self_attn_weights`

Occurrences: 2

Context: ...          # Self Attention         hidden_states, self_attn_weights = self.self_attn(             hidden_states=hidde...

[View in documentation](modular_biogpt.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...oatTensor`): input to the layer of shape `(batch, seq_len, embed_dim)`             attention_mask (`torch.F...

[View in documentation](modular_biogpt.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ...micCache(config=self.config)          batch_size, seq_length = inputs_embeds.size()[:-1]         past_key_valu...

[View in documentation](modular_biogpt.py_docs.md)

### `sequence_length`

Occurrences: 8

Context: ...    cache_position (`torch.LongTensor` of shape `(sequence_length)`, *optional*):                 Indices depicting...

[View in documentation](modular_biogpt.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...         return self.biogpt.embed_tokens      def set_input_embeddings(self, value):         self.biogpt.embed_tokens = ...

[View in documentation](modular_biogpt.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...):         return self.output_projection      def set_output_embeddings(self, new_embeddings):         self.output_projec...

[View in documentation](modular_biogpt.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modular_biogpt.py_docs.md)

### `slice_indices`

Occurrences: 4

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_biogpt.py_docs.md)

### `src_len`

Occurrences: 1

Context: ...mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated by very la...

[View in documentation](modular_biogpt.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...BioGptConfig     base_model_prefix = "biogpt"     supports_gradient_checkpointing = True     _supports_flash_attn = True     _suppo...

[View in documentation](modular_biogpt.py_docs.md)

### `tgt_len`

Occurrences: 1

Context: ...ttention mask of size                 `(batch, 1, tgt_len, src_len)` where padding elements are indicated b...

[View in documentation](modular_biogpt.py_docs.md)

### `token_type_ids`

Occurrences: 1

Context: ...t_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_biogpt.py_docs.md)

### `torch`

Occurrences: 54

Context: ...t math from typing import Optional, Union  import torch import torch.nn as nn from torch.nn import BCEWit...

[View in documentation](modular_biogpt.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...yping import Optional, Union  import torch import torch.nn as nn from torch.nn import BCEWithLogitsLoss, Cro...

[View in documentation](modular_biogpt.py_docs.md)

### `transformer_outputs`

Occurrences: 11

Context: ...ot None else self.config.use_return_dict          transformer_outputs = self.biogpt(             input_ids,            ...

[View in documentation](modular_biogpt.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...els.view(-1), torch.tensor(loss_fct.ignore_index).type_as(labels)                 )                 loss = ...

[View in documentation](modular_biogpt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...se. """PyTorch BioGPT model."""  import math from typing import Optional, Union  import torch import torch...

[View in documentation](modular_biogpt.py_docs.md)

### `use_cache`

Occurrences: 27

Context: ...utput_attentions: Optional[bool] = False,         use_cache: Optional[bool] = True,         position_ids: Opt...

[View in documentation](modular_biogpt.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # retrieve input_ids and inputs_embeds  ...

[View in documentation](modular_biogpt.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...s = BioGptScaledWordEmbedding(             config.vocab_size, self.embed_dim, self.padding_idx, embed_scale=em...

[View in documentation](modular_biogpt.py_docs.md)

### `warning_once`

Occurrences: 3

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache=True` is incompa...

[View in documentation](modular_biogpt.py_docs.md)

