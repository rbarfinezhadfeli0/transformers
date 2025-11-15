# Keywords: modular_roberta.py

**File**: `src/transformers/models/roberta/modular_roberta.py`
**Keywords extracted**: 150

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...formers import AutoTokenizer, RobertaForCausalLM, AutoConfig         >>> import torch          >>> tokenizer =...

[View in documentation](modular_roberta.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...   ```python         >>> from transformers import AutoTokenizer, RobertaForCausalLM, AutoConfig         >>> impor...

[View in documentation](modular_roberta.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ... torch import torch.nn as nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modular_roberta.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 2

Context: ...rationMixin from ...modeling_outputs import (     BaseModelOutputWithPoolingAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Maske...

[View in documentation](modular_roberta.py_docs.md)

### `BertCrossAttention`

Occurrences: 2

Context: ...can_return_tuple from ..bert.modeling_bert import BertCrossAttention, BertEmbeddings, BertLayer, BertModel, BertSelfAt...

[View in documentation](modular_roberta.py_docs.md)

### `BertEmbeddings`

Occurrences: 2

Context: ...m ..bert.modeling_bert import BertCrossAttention, BertEmbeddings, BertLayer, BertModel, BertSelfAttention from .co...

[View in documentation](modular_roberta.py_docs.md)

### `BertLayer`

Occurrences: 2

Context: ...g_bert import BertCrossAttention, BertEmbeddings, BertLayer, BertModel, BertSelfAttention from .configuration...

[View in documentation](modular_roberta.py_docs.md)

### `BertModel`

Occurrences: 2

Context: ...rt BertCrossAttention, BertEmbeddings, BertLayer, BertModel, BertSelfAttention from .configuration_roberta im...

[View in documentation](modular_roberta.py_docs.md)

### `BertSelfAttention`

Occurrences: 2

Context: ...sAttention, BertEmbeddings, BertLayer, BertModel, BertSelfAttention from .configuration_roberta import RobertaConfig ...

[View in documentation](modular_roberta.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 6

Context: ....nn as nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modular_roberta.py_docs.md)

### `FloatTensor`

Occurrences: 19

Context: ...or] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past_key_values_length: int = 0,...

[View in documentation](modular_roberta.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...activations import gelu from ...generation import GenerationMixin from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modular_roberta.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... 2018 The Google AI Language Team Authors and The HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](modular_roberta.py_docs.md)

### `LayerNorm`

Occurrences: 2

Context: ... + position_embeddings          embeddings = self.LayerNorm(embeddings)         embeddings = self.dropout(emb...

[View in documentation](modular_roberta.py_docs.md)

### `LongTensor`

Occurrences: 41

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modular_roberta.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...utputWithCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modular_roberta.py_docs.md)

### `Optional`

Occurrences: 49

Context: ... """PyTorch RoBERTa model."""  from typing import Optional, Union  import torch import torch.nn as nn from t...

[View in documentation](modular_roberta.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_roberta.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modular_roberta.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch RoBERTa model."""  from typing import Optional, U...

[View in documentation](modular_roberta.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modular_roberta.py_docs.md)

### `RobertaClassificationHead`

Occurrences: 2

Context: ...dd_pooling_layer=False)         self.classifier = RobertaClassificationHead(config)          # Initialize weights and apply f...

[View in documentation](modular_roberta.py_docs.md)

### `RobertaConfig`

Occurrences: 2

Context: ...tSelfAttention from .configuration_roberta import RobertaConfig   logger = logging.get_logger(__name__)   class R...

[View in documentation](modular_roberta.py_docs.md)

### `RobertaCrossAttention`

Occurrences: 2

Context: ...elfAttention(BertSelfAttention):     pass   class RobertaCrossAttention(BertCrossAttention):     pass   class RobertaLaye...

[View in documentation](modular_roberta.py_docs.md)

### `RobertaEmbeddings`

Occurrences: 1

Context: ...g   logger = logging.get_logger(__name__)   class RobertaEmbeddings(BertEmbeddings):     def __init__(self, config): ...

[View in documentation](modular_roberta.py_docs.md)

### `RobertaForCausalLM`

Occurrences: 4

Context: ... head on top for CLM fine-tuning.     """ ) class RobertaForCausalLM(RobertaPreTrainedModel, GenerationMixin):     _ti...

[View in documentation](modular_roberta.py_docs.md)

### `RobertaForMaskedLM`

Occurrences: 3

Context: ...oss_attentions,         )   @auto_docstring class RobertaForMaskedLM(RobertaPreTrainedModel):     _tied_weights_keys =...

[View in documentation](modular_roberta.py_docs.md)

### `RobertaForMultipleChoice`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class RobertaForMultipleChoice(RobertaPreTrainedModel):     def __init__(self, c...

[View in documentation](modular_roberta.py_docs.md)

### `RobertaForQuestionAnswering`

Occurrences: 2

Context: ..._proj(x)         return x   @auto_docstring class RobertaForQuestionAnswering(RobertaPreTrainedModel):     def __init__(self, c...

[View in documentation](modular_roberta.py_docs.md)

### `RobertaForSequenceClassification`

Occurrences: 2

Context: ...oled output) e.g. for GLUE tasks.     """ ) class RobertaForSequenceClassification(RobertaPreTrainedModel):     def __init__(self, c...

[View in documentation](modular_roberta.py_docs.md)

### `RobertaForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class RobertaForTokenClassification(RobertaPreTrainedModel):     def __init__(self, c...

[View in documentation](modular_roberta.py_docs.md)

### `RobertaLMHead`

Occurrences: 4

Context: ...nit_weights(module)         if isinstance(module, RobertaLMHead):             init.zeros_(module.bias)   class Ro...

[View in documentation](modular_roberta.py_docs.md)

### `RobertaLayer`

Occurrences: 2

Context: ...ssAttention(BertCrossAttention):     pass   class RobertaLayer(BertLayer):     pass   @auto_docstring class Robe...

[View in documentation](modular_roberta.py_docs.md)

### `RobertaModel`

Occurrences: 8

Context: ...ad):             init.zeros_(module.bias)   class RobertaModel(BertModel):     def __init__(self, config, add_po...

[View in documentation](modular_roberta.py_docs.md)

### `RobertaPreTrainedModel`

Occurrences: 8

Context: ...ayer(BertLayer):     pass   @auto_docstring class RobertaPreTrainedModel(PreTrainedModel):     config_class = RobertaConfi...

[View in documentation](modular_roberta.py_docs.md)

### `RobertaSelfAttention`

Occurrences: 2

Context: ... incremental_indices.long() + padding_idx   class RobertaSelfAttention(BertSelfAttention):     pass   class RobertaCross...

[View in documentation](modular_roberta.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modular_roberta.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modular_roberta.py_docs.md)

### `TransformersKwargs`

Occurrences: 7

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic im...

[View in documentation](modular_roberta.py_docs.md)

### `Unpack`

Occurrences: 7

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_roberta.py_docs.md)

### `__init__`

Occurrences: 20

Context: ... class RobertaEmbeddings(BertEmbeddings):     def __init__(self, config):         super().__init__(config)  ...

[View in documentation](modular_roberta.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...ossAttention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modular_roberta.py_docs.md)

### `add_pooling_layer`

Occurrences: 6

Context: ...aModel(BertModel):     def __init__(self, config, add_pooling_layer=True):         super().__init__(self, config)   @...

[View in documentation](modular_roberta.py_docs.md)

### `attention_mask`

Occurrences: 20

Context: ...t_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.FloatTensor] = None,         toke...

[View in documentation](modular_roberta.py_docs.md)

### `auto_docstring`

Occurrences: 14

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic import can_return_...

[View in documentation](modular_roberta.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...ainedModel):     config_class = RobertaConfig     base_model_prefix = "roberta"     supports_gradient_checkpointing =...

[View in documentation](modular_roberta.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ... input_shape = inputs_embeds.size()[:-1]          batch_size, seq_length = input_shape          # Setting the ...

[View in documentation](modular_roberta.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 4

Context: ...== effective bsz (input_shape[0])                 buffered_token_type_ids = self.token_type_ids.expand(position_ids.shape[0...

[View in documentation](modular_roberta.py_docs.md)

### `cache_position`

Occurrences: 3

Context: ...        use_cache: Optional[bool] = None,         cache_position: Optional[torch.Tensor] = None,         logits_to...

[View in documentation](modular_roberta.py_docs.md)

### `can_return_tuple`

Occurrences: 7

Context: ...o_docstring, logging from ...utils.generic import can_return_tuple from ..bert.modeling_bert import BertCrossAttenti...

[View in documentation](modular_roberta.py_docs.md)

### `classifier_dropout`

Occurrences: 8

Context: ...rtaModel(config, add_pooling_layer=False)         classifier_dropout = (             config.classifier_dropout if conf...

[View in documentation](modular_roberta.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...lass RobertaPreTrainedModel(PreTrainedModel):     config_class = RobertaConfig     base_model_prefix = "roberta"...

[View in documentation](modular_roberta.py_docs.md)

### `configuration_roberta`

Occurrences: 1

Context: ...gs, BertLayer, BertModel, BertSelfAttention from .configuration_roberta import RobertaConfig   logger = logging.get_logge...

[View in documentation](modular_roberta.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 2

Context: ...emain padded.                 position_ids = self.create_position_ids_from_input_ids(                     input_ids, self.padding_idx,...

[View in documentation](modular_roberta.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 2

Context: ...        else:                 position_ids = self.create_position_ids_from_inputs_embeds(inputs_embeds, self.padding_idx)          if inpu...

[View in documentation](modular_roberta.py_docs.md)

### `cross_attentions`

Occurrences: 3

Context: ...     "attentions": RobertaSelfAttention,         "cross_attentions": RobertaCrossAttention,     }      @torch.no_gra...

[View in documentation](modular_roberta.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...r().__init__(self, config)   @auto_docstring(     custom_intro="""     RoBERTa Model with a `language modeling` ...

[View in documentation](modular_roberta.py_docs.md)

### `encoder_attention_mask`

Occurrences: 6

Context: ...ates: Optional[torch.FloatTensor] = None,         encoder_attention_mask: Optional[torch.FloatTensor] = None,         labe...

[View in documentation](modular_roberta.py_docs.md)

### `encoder_hidden_states`

Occurrences: 6

Context: ...beds: Optional[torch.FloatTensor] = None,         encoder_hidden_states: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modular_roberta.py_docs.md)

### `end_logits`

Occurrences: 6

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modular_roberta.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modular_roberta.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_roberta.py_docs.md)

### `fairseq`

Occurrences: 1

Context: ...ymbols         are ignored. This is modified from fairseq's `utils.make_positions`.          Args:         ...

[View in documentation](modular_roberta.py_docs.md)

### `flat_attention_mask`

Occurrences: 2

Context: ...) if token_type_ids is not None else None         flat_attention_mask = attention_mask.view(-1, attention_mask.size(-1)...

[View in documentation](modular_roberta.py_docs.md)

### `flat_input_ids`

Occurrences: 2

Context: ... is not None else inputs_embeds.shape[1]          flat_input_ids = input_ids.view(-1, input_ids.size(-1)) if input...

[View in documentation](modular_roberta.py_docs.md)

### `flat_inputs_embeds`

Occurrences: 2

Context: ...) if attention_mask is not None else None         flat_inputs_embeds = (             inputs_embeds.view(-1, inputs_emb...

[View in documentation](modular_roberta.py_docs.md)

### `flat_position_ids`

Occurrences: 2

Context: ...e(-1)) if input_ids is not None else None         flat_position_ids = position_ids.view(-1, position_ids.size(-1)) if...

[View in documentation](modular_roberta.py_docs.md)

### `flat_token_type_ids`

Occurrences: 2

Context: ...1)) if position_ids is not None else None         flat_token_type_ids = token_type_ids.view(-1, token_type_ids.size(-1)...

[View in documentation](modular_roberta.py_docs.md)

### `forward`

Occurrences: 9

Context: ..., padding_idx=self.padding_idx         )      def forward(         self,         input_ids: Optional[torch....

[View in documentation](modular_roberta.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("FacebookAI/roberta-base")         >>> config = A...

[View in documentation](modular_roberta.py_docs.md)

### `gelu`

Occurrences: 2

Context: ...initialization as init from ...activations import gelu from ...generation import GenerationMixin from .....

[View in documentation](modular_roberta.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...n_roberta import RobertaConfig   logger = logging.get_logger(__name__)   class RobertaEmbeddings(BertEmbedding...

[View in documentation](modular_roberta.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.lm_head.decoder      d...

[View in documentation](modular_roberta.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...(config)         self.dropout = nn.Dropout(config.hidden_dropout_prob)         self.classifier = nn.Linear(config.hidde...

[View in documentation](modular_roberta.py_docs.md)

### `hidden_size`

Occurrences: 12

Context: ...           config.max_position_embeddings, config.hidden_size, padding_idx=self.padding_idx         )      def ...

[View in documentation](modular_roberta.py_docs.md)

### `hidden_states`

Occurrences: 15

Context: ...ckend = True     _can_record_outputs = {         "hidden_states": RobertaLayer,         "attentions": RobertaSelf...

[View in documentation](modular_roberta.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modular_roberta.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modular_roberta.py_docs.md)

### `incremental_indices`

Occurrences: 2

Context: ...   mask = input_ids.ne(padding_idx).int()         incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past...

[View in documentation](modular_roberta.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import gelu from ...g...

[View in documentation](modular_roberta.py_docs.md)

### `input_ids`

Occurrences: 30

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         token...

[View in documentation](modular_roberta.py_docs.md)

### `input_shape`

Occurrences: 8

Context: ...x)          if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modular_roberta.py_docs.md)

### `inputs_embeds`

Occurrences: 33

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modular_roberta.py_docs.md)

### `is_decoder`

Occurrences: 5

Context: ...  super().__init__(config)          if not config.is_decoder:             logger.warning("If you want to use `...

[View in documentation](modular_roberta.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...wargs,         )          hidden_states = outputs.last_hidden_state         # Only compute necessary logits, and do n...

[View in documentation](modular_roberta.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modular_roberta.py_docs.md)

### `layer_norm_eps`

Occurrences: 1

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)          self.decoder = nn.Linear(config.hidden_...

[View in documentation](modular_roberta.py_docs.md)

### `lm_head`

Occurrences: 14

Context: ...rationMixin):     _tied_weights_keys = {         "lm_head.decoder.weight": "roberta.embeddings.word_embeddi...

[View in documentation](modular_roberta.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_roberta.py_docs.md)

### `loss_fct`

Occurrences: 16

Context: ...= labels.to(prediction_scores.device)             loss_fct = CrossEntropyLoss()             masked_lm_loss =...

[View in documentation](modular_roberta.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modular_roberta.py_docs.md)

### `make_positions`

Occurrences: 1

Context: ...e ignored. This is modified from fairseq's `utils.make_positions`.          Args:             x: torch.Tensor x:  ...

[View in documentation](modular_roberta.py_docs.md)

### `masked_lm_loss`

Occurrences: 3

Context: ...n_scores = self.lm_head(sequence_output)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modular_roberta.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...ion_embeddings = nn.Embedding(             config.max_position_embeddings, config.hidden_size, padding_idx=self.padding_idx...

[View in documentation](modular_roberta.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...utils.generic import can_return_tuple from ..bert.modeling_bert import BertCrossAttention, BertEmbeddings, BertLa...

[View in documentation](modular_roberta.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import (     BaseModelOutputWithPoolingAndCrossAt...

[View in documentation](modular_roberta.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modular_roberta.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modular_roberta.py_docs.md)

### `new_embeddings`

Occurrences: 4

Context: ...head.decoder      def set_output_embeddings(self, new_embeddings):         self.lm_head.decoder = new_embeddings  ...

[View in documentation](modular_roberta.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ntions": RobertaCrossAttention,     }      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modular_roberta.py_docs.md)

### `num_choices`

Occurrences: 8

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modular_roberta.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.config = config ...

[View in documentation](modular_roberta.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...out = nn.Dropout(classifier_dropout)         self.out_proj = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modular_roberta.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...       super().__init__(config)          del self.pad_token_id         del self.position_embeddings          sel...

[View in documentation](modular_roberta.py_docs.md)

### `padding_idx`

Occurrences: 12

Context: ...       del self.position_embeddings          self.padding_idx = config.pad_token_id         self.position_embed...

[View in documentation](modular_roberta.py_docs.md)

### `past_key_values`

Occurrences: 5

Context: ...abels: Optional[torch.LongTensor] = None,         past_key_values: Optional[tuple[tuple[torch.FloatTensor]]] = None...

[View in documentation](modular_roberta.py_docs.md)

### `past_key_values_length`

Occurrences: 4

Context: ...beds: Optional[torch.FloatTensor] = None,         past_key_values_length: int = 0,     ):         if position_ids is None:...

[View in documentation](modular_roberta.py_docs.md)

### `pooled_output`

Occurrences: 4

Context: ...ict=True,             **kwargs,         )         pooled_output = outputs[1]          pooled_output = self.dropou...

[View in documentation](modular_roberta.py_docs.md)

### `position_embeddings`

Occurrences: 5

Context: ...)          del self.pad_token_id         del self.position_embeddings          self.padding_idx = config.pad_token_id  ...

[View in documentation](modular_roberta.py_docs.md)

### `position_ids`

Occurrences: 31

Context: ...e_ids: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.LongTensor] = None,         input...

[View in documentation](modular_roberta.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...e weights and apply final processing         self.post_init()      def get_output_embeddings(self):         r...

[View in documentation](modular_roberta.py_docs.md)

### `prediction_logits`

Occurrences: 1

Context: ...       >>> outputs = model(**inputs)          >>> prediction_logits = outputs.logits         ```"""         if labels...

[View in documentation](modular_roberta.py_docs.md)

### `prediction_scores`

Occurrences: 4

Context: ...   )         sequence_output = outputs[0]         prediction_scores = self.lm_head(sequence_output)          masked_l...

[View in documentation](modular_roberta.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...bels.to(logits.device)             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modular_roberta.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_roberta.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...del(config, add_pooling_layer=False)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modular_roberta.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modular_roberta.py_docs.md)

### `return_dict`

Occurrences: 6

Context: ...       cache_position=cache_position,             return_dict=True,             **kwargs,         )          hi...

[View in documentation](modular_roberta.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...  >>> inputs = tokenizer("Hello, my dog is cute", return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modular_roberta.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ... = inputs_embeds.size()[:-1]          batch_size, seq_length = input_shape          # Setting the token_type_i...

[View in documentation](modular_roberta.py_docs.md)

### `sequence_length`

Occurrences: 14

Context: ...  input_shape = inputs_embeds.size()[:-1]         sequence_length = input_shape[1]          position_ids = torch.ar...

[View in documentation](modular_roberta.py_docs.md)

### `sequence_output`

Occurrences: 10

Context: ...ict=True,             **kwargs,         )         sequence_output = outputs[0]         prediction_scores = self.lm_...

[View in documentation](modular_roberta.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...lf):         return self.lm_head.decoder      def set_output_embeddings(self, new_embeddings):         self.lm_head.decod...

[View in documentation](modular_roberta.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modular_roberta.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_roberta.py_docs.md)

### `start_logits`

Occurrences: 7

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modular_roberta.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modular_roberta.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modular_roberta.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...bertaConfig     base_model_prefix = "roberta"     supports_gradient_checkpointing = True     _supports_flash_attn = True     _suppo...

[View in documentation](modular_roberta.py_docs.md)

### `token_type_embeddings`

Occurrences: 3

Context: ..._embeds = self.word_embeddings(input_ids)         token_type_embeddings = self.token_type_embeddings(token_type_ids)     ...

[View in documentation](modular_roberta.py_docs.md)

### `token_type_ids`

Occurrences: 35

Context: ...t_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modular_roberta.py_docs.md)

### `torch`

Occurrences: 87

Context: ...l."""  from typing import Optional, Union  import torch import torch.nn as nn from torch.nn import BCEWit...

[View in documentation](modular_roberta.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...yping import Optional, Union  import torch import torch.nn as nn from torch.nn import BCEWithLogitsLoss, Cro...

[View in documentation](modular_roberta.py_docs.md)

### `total_loss`

Occurrences: 3

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modular_roberta.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Example:          ```python         >>> from transformers import AutoTokenizer, RobertaForCausalLM, AutoCon...

[View in documentation](modular_roberta.py_docs.md)

### `type_as`

Occurrences: 1

Context: ... incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past_key_values_length) * mask         re...

[View in documentation](modular_roberta.py_docs.md)

### `type_vocab_size`

Occurrences: 12

Context: ... only be used when the model is initialized with `type_vocab_size` parameter with value             >= 2. All the v...

[View in documentation](modular_roberta.py_docs.md)

### `typing`

Occurrences: 1

Context: ...r the License. """PyTorch RoBERTa model."""  from typing import Optional, Union  import torch import torch...

[View in documentation](modular_roberta.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...[tuple[tuple[torch.FloatTensor]]] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_roberta.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...s should be in             `[-100, 0, ..., config.vocab_size]` (see `input_ids` docstring) Tokens with indices...

[View in documentation](modular_roberta.py_docs.md)

### `word_embeddings`

Occurrences: 3

Context: ..._embeds is None:             inputs_embeds = self.word_embeddings(input_ids)         token_type_embeddings = self.t...

[View in documentation](modular_roberta.py_docs.md)

