# Keywords: modular_data2vec_text.py

**File**: `src/transformers/models/data2vec/modular_data2vec_text.py`
**Keywords extracted**: 125

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 3

Context: ...   ```python         >>> from transformers import AutoTokenizer, Data2VecTextForCausalLM, Data2VecTextConfig     ...

[View in documentation](modular_data2vec_text.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ... torch import torch.nn as nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...generation im...

[View in documentation](modular_data2vec_text.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 2

Context: ...rationMixin from ...modeling_outputs import (     BaseModelOutputWithPoolingAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Maske...

[View in documentation](modular_data2vec_text.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 6

Context: ....nn as nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...generation import GenerationMix...

[View in documentation](modular_data2vec_text.py_docs.md)

### `Data2VecTextClassificationHead`

Occurrences: 2

Context: ...ta2VecTextLMHead(RobertaLMHead):     pass   class Data2VecTextClassificationHead(RobertaClassificationHead):     pass   @auto_docs...

[View in documentation](modular_data2vec_text.py_docs.md)

### `Data2VecTextConfig`

Occurrences: 4

Context: ...ntion, ) from .configuration_data2vec_text import Data2VecTextConfig   logger = logging.get_logger(__name__)   class D...

[View in documentation](modular_data2vec_text.py_docs.md)

### `Data2VecTextCrossAttention`

Occurrences: 2

Context: ...Attention(RobertaSelfAttention):     pass   class Data2VecTextCrossAttention(RobertaCrossAttention):     pass   class Data2Vec...

[View in documentation](modular_data2vec_text.py_docs.md)

### `Data2VecTextEmbeddings`

Occurrences: 1

Context: ...g   logger = logging.get_logger(__name__)   class Data2VecTextEmbeddings(RobertaEmbeddings):     pass   class Data2VecText...

[View in documentation](modular_data2vec_text.py_docs.md)

### `Data2VecTextForCausalLM`

Occurrences: 4

Context: ... head on top for CLM fine-tuning.     """ ) class Data2VecTextForCausalLM(Data2VecTextPreTrainedModel, GenerationMixin):   ...

[View in documentation](modular_data2vec_text.py_docs.md)

### `Data2VecTextForMaskedLM`

Occurrences: 3

Context: ...oss_attentions,         )   @auto_docstring class Data2VecTextForMaskedLM(Data2VecTextPreTrainedModel):     _tied_weights_k...

[View in documentation](modular_data2vec_text.py_docs.md)

### `Data2VecTextForMultipleChoice`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class Data2VecTextForMultipleChoice(Data2VecTextPreTrainedModel):     def __init__(se...

[View in documentation](modular_data2vec_text.py_docs.md)

### `Data2VecTextForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class Data2VecTextForQuestionAnswering(Data2VecTextPreTrainedModel):     def __init__(se...

[View in documentation](modular_data2vec_text.py_docs.md)

### `Data2VecTextForSequenceClassification`

Occurrences: 2

Context: ...oled output) e.g. for GLUE tasks.     """ ) class Data2VecTextForSequenceClassification(Data2VecTextPreTrainedModel):     def __init__(se...

[View in documentation](modular_data2vec_text.py_docs.md)

### `Data2VecTextForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class Data2VecTextForTokenClassification(Data2VecTextPreTrainedModel):     def __init__(se...

[View in documentation](modular_data2vec_text.py_docs.md)

### `Data2VecTextLMHead`

Occurrences: 3

Context: ...Data2VecTextModel(RobertaModel):     pass   class Data2VecTextLMHead(RobertaLMHead):     pass   class Data2VecTextClas...

[View in documentation](modular_data2vec_text.py_docs.md)

### `Data2VecTextLayer`

Occurrences: 3

Context: ...ttention(RobertaCrossAttention):     pass   class Data2VecTextLayer(RobertaLayer):     pass   @auto_docstring class D...

[View in documentation](modular_data2vec_text.py_docs.md)

### `Data2VecTextModel`

Occurrences: 8

Context: ...TextCrossAttention,     }   @auto_docstring class Data2VecTextModel(RobertaModel):     pass   class Data2VecTextLMHea...

[View in documentation](modular_data2vec_text.py_docs.md)

### `Data2VecTextPreTrainedModel`

Occurrences: 8

Context: ...r(RobertaLayer):     pass   @auto_docstring class Data2VecTextPreTrainedModel(PreTrainedModel):     config_class = Data2VecText...

[View in documentation](modular_data2vec_text.py_docs.md)

### `Data2VecTextSelfAttention`

Occurrences: 2

Context: ...xtEmbeddings(RobertaEmbeddings):     pass   class Data2VecTextSelfAttention(RobertaSelfAttention):     pass   class Data2VecT...

[View in documentation](modular_data2vec_text.py_docs.md)

### `FloatTensor`

Occurrences: 18

Context: ...r] = None,         attention_mask: Optional[torch.FloatTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modular_data2vec_text.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ssEntropyLoss, MSELoss  from ...generation import GenerationMixin from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modular_data2vec_text.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modular_data2vec_text.py_docs.md)

### `LongTensor`

Occurrences: 33

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.F...

[View in documentation](modular_data2vec_text.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...utputWithCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modular_data2vec_text.py_docs.md)

### `Optional`

Occurrences: 45

Context: ...yTorch Data2VecText model."""  from typing import Optional, Union  import torch import torch.nn as nn from t...

[View in documentation](modular_data2vec_text.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_data2vec_text.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modular_data2vec_text.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Data2VecText model."""  from typing import Option...

[View in documentation](modular_data2vec_text.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modular_data2vec_text.py_docs.md)

### `RobertaClassificationHead`

Occurrences: 2

Context: ...uple from ..roberta.modeling_roberta import (     RobertaClassificationHead,     RobertaCrossAttention,     RobertaEmbeddings...

[View in documentation](modular_data2vec_text.py_docs.md)

### `RobertaCrossAttention`

Occurrences: 2

Context: ...berta import (     RobertaClassificationHead,     RobertaCrossAttention,     RobertaEmbeddings,     RobertaLayer,     Rob...

[View in documentation](modular_data2vec_text.py_docs.md)

### `RobertaEmbeddings`

Occurrences: 2

Context: ...lassificationHead,     RobertaCrossAttention,     RobertaEmbeddings,     RobertaLayer,     RobertaLMHead,     Roberta...

[View in documentation](modular_data2vec_text.py_docs.md)

### `RobertaLayer`

Occurrences: 2

Context: ...RobertaCrossAttention,     RobertaEmbeddings,     RobertaLayer,     RobertaLMHead,     RobertaModel,     Roberta...

[View in documentation](modular_data2vec_text.py_docs.md)

### `RobertaModel`

Occurrences: 2

Context: ...eddings,     RobertaLayer,     RobertaLMHead,     RobertaModel,     RobertaSelfAttention, ) from .configuration_...

[View in documentation](modular_data2vec_text.py_docs.md)

### `RobertaSelfAttention`

Occurrences: 2

Context: ...taLayer,     RobertaLMHead,     RobertaModel,     RobertaSelfAttention, ) from .configuration_data2vec_text import Data2...

[View in documentation](modular_data2vec_text.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modular_data2vec_text.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modular_data2vec_text.py_docs.md)

### `TransformersKwargs`

Occurrences: 7

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic im...

[View in documentation](modular_data2vec_text.py_docs.md)

### `Unpack`

Occurrences: 7

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_data2vec_text.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...ead.decoder.bias": "lm_head.bias",     }      def __init__(self, config):         super().__init__(config)  ...

[View in documentation](modular_data2vec_text.py_docs.md)

### `add_pooling_layer`

Occurrences: 5

Context: ...   self.data2vec_text = Data2VecTextModel(config, add_pooling_layer=False)         self.lm_head = Data2VecTextLMHead(...

[View in documentation](modular_data2vec_text.py_docs.md)

### `attention_mask`

Occurrences: 20

Context: ...t_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.FloatTensor] = None,         toke...

[View in documentation](modular_data2vec_text.py_docs.md)

### `auto_docstring`

Occurrences: 15

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic import can_return_...

[View in documentation](modular_data2vec_text.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...Model):     config_class = Data2VecTextConfig     base_model_prefix = "data2vec_text"     supports_gradient_checkpoin...

[View in documentation](modular_data2vec_text.py_docs.md)

### `batch_size`

Occurrences: 9

Context: ..."""         labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labe...

[View in documentation](modular_data2vec_text.py_docs.md)

### `cache_position`

Occurrences: 3

Context: ...        use_cache: Optional[bool] = None,         cache_position: Optional[torch.Tensor] = None,         logits_to...

[View in documentation](modular_data2vec_text.py_docs.md)

### `can_return_tuple`

Occurrences: 7

Context: ...o_docstring, logging from ...utils.generic import can_return_tuple from ..roberta.modeling_roberta import (     Robe...

[View in documentation](modular_data2vec_text.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...extModel(config, add_pooling_layer=False)         classifier_dropout = (             config.classifier_dropout if conf...

[View in documentation](modular_data2vec_text.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...Data2VecTextPreTrainedModel(PreTrainedModel):     config_class = Data2VecTextConfig     base_model_prefix = "dat...

[View in documentation](modular_data2vec_text.py_docs.md)

### `cross_attentions`

Occurrences: 3

Context: ..."attentions": Data2VecTextSelfAttention,         "cross_attentions": Data2VecTextCrossAttention,     }   @auto_docst...

[View in documentation](modular_data2vec_text.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ssificationHead):     pass   @auto_docstring(     custom_intro="""     Data2VecText Model with a `language model...

[View in documentation](modular_data2vec_text.py_docs.md)

### `encoder_attention_mask`

Occurrences: 6

Context: ...ates: Optional[torch.FloatTensor] = None,         encoder_attention_mask: Optional[torch.FloatTensor] = None,         labe...

[View in documentation](modular_data2vec_text.py_docs.md)

### `encoder_hidden_states`

Occurrences: 6

Context: ...beds: Optional[torch.FloatTensor] = None,         encoder_hidden_states: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modular_data2vec_text.py_docs.md)

### `end_logits`

Occurrences: 6

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modular_data2vec_text.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modular_data2vec_text.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_data2vec_text.py_docs.md)

### `flat_attention_mask`

Occurrences: 2

Context: ...) if token_type_ids is not None else None         flat_attention_mask = attention_mask.view(-1, attention_mask.size(-1)...

[View in documentation](modular_data2vec_text.py_docs.md)

### `flat_input_ids`

Occurrences: 2

Context: ... is not None else inputs_embeds.shape[1]          flat_input_ids = input_ids.view(-1, input_ids.size(-1)) if input...

[View in documentation](modular_data2vec_text.py_docs.md)

### `flat_inputs_embeds`

Occurrences: 2

Context: ...) if attention_mask is not None else None         flat_inputs_embeds = (             inputs_embeds.view(-1, inputs_emb...

[View in documentation](modular_data2vec_text.py_docs.md)

### `flat_position_ids`

Occurrences: 2

Context: ...e(-1)) if input_ids is not None else None         flat_position_ids = position_ids.view(-1, position_ids.size(-1)) if...

[View in documentation](modular_data2vec_text.py_docs.md)

### `flat_token_type_ids`

Occurrences: 2

Context: ...1)) if position_ids is not None else None         flat_token_type_ids = token_type_ids.view(-1, token_type_ids.size(-1)...

[View in documentation](modular_data2vec_text.py_docs.md)

### `forward`

Occurrences: 6

Context: ...    @can_return_tuple     @auto_docstring     def forward(         self,         input_ids: Optional[torch....

[View in documentation](modular_data2vec_text.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("facebook/data2vec-text-base")         >>> config...

[View in documentation](modular_data2vec_text.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...text import Data2VecTextConfig   logger = logging.get_logger(__name__)   class Data2VecTextEmbeddings(RobertaE...

[View in documentation](modular_data2vec_text.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.lm_head.decoder      d...

[View in documentation](modular_data2vec_text.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ...(config)         self.dropout = nn.Dropout(config.hidden_dropout_prob)         self.classifier = nn.Linear(config.hidde...

[View in documentation](modular_data2vec_text.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ..._prob)         self.classifier = nn.Linear(config.hidden_size, 1)          # Initialize weights and apply final...

[View in documentation](modular_data2vec_text.py_docs.md)

### `hidden_states`

Occurrences: 15

Context: ...ckend = True     _can_record_outputs = {         "hidden_states": Data2VecTextLayer,         "attentions": Data2V...

[View in documentation](modular_data2vec_text.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modular_data2vec_text.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modular_data2vec_text.py_docs.md)

### `input_ids`

Occurrences: 22

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_data2vec_text.py_docs.md)

### `inputs_embeds`

Occurrences: 23

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modular_data2vec_text.py_docs.md)

### `is_decoder`

Occurrences: 5

Context: ...  super().__init__(config)          if not config.is_decoder:             logger.warning("If you want to use `...

[View in documentation](modular_data2vec_text.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...wargs,         )          hidden_states = outputs.last_hidden_state         # Only compute necessary logits, and do n...

[View in documentation](modular_data2vec_text.py_docs.md)

### `lm_head`

Occurrences: 14

Context: ...rationMixin):     _tied_weights_keys = {         "lm_head.decoder.weight": "data2vec_text.embeddings.word_e...

[View in documentation](modular_data2vec_text.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_data2vec_text.py_docs.md)

### `loss_fct`

Occurrences: 16

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()              labels = labels...

[View in documentation](modular_data2vec_text.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modular_data2vec_text.py_docs.md)

### `masked_lm_loss`

Occurrences: 3

Context: ...n_scores = self.lm_head(sequence_output)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modular_data2vec_text.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...gs. Selected in the range `[0,             config.max_position_embeddings - 1]`.              [What are position IDs?](../g...

[View in documentation](modular_data2vec_text.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import (     BaseModelOutputWithPoolingAndCrossAt...

[View in documentation](modular_data2vec_text.py_docs.md)

### `modeling_roberta`

Occurrences: 1

Context: ...ls.generic import can_return_tuple from ..roberta.modeling_roberta import (     RobertaClassificationHead,     Rober...

[View in documentation](modular_data2vec_text.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modular_data2vec_text.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modular_data2vec_text.py_docs.md)

### `new_embeddings`

Occurrences: 4

Context: ...head.decoder      def set_output_embeddings(self, new_embeddings):         self.lm_head.decoder = new_embeddings  ...

[View in documentation](modular_data2vec_text.py_docs.md)

### `num_choices`

Occurrences: 8

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modular_data2vec_text.py_docs.md)

### `num_labels`

Occurrences: 17

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.config = config ...

[View in documentation](modular_data2vec_text.py_docs.md)

### `past_key_values`

Occurrences: 5

Context: ...abels: Optional[torch.LongTensor] = None,         past_key_values: Optional[tuple[tuple[torch.FloatTensor]]] = None...

[View in documentation](modular_data2vec_text.py_docs.md)

### `pooled_output`

Occurrences: 4

Context: ...ict=True,             **kwargs,         )         pooled_output = outputs[1]          pooled_output = self.dropou...

[View in documentation](modular_data2vec_text.py_docs.md)

### `position_ids`

Occurrences: 21

Context: ...e_ids: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.LongTensor] = None,         input...

[View in documentation](modular_data2vec_text.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...e weights and apply final processing         self.post_init()      def get_output_embeddings(self):         r...

[View in documentation](modular_data2vec_text.py_docs.md)

### `prediction_logits`

Occurrences: 1

Context: ...       >>> outputs = model(**inputs)          >>> prediction_logits = outputs.logits         ```"""         if labels...

[View in documentation](modular_data2vec_text.py_docs.md)

### `prediction_scores`

Occurrences: 4

Context: ...   )         sequence_output = outputs[0]         prediction_scores = self.lm_head(sequence_output)          masked_l...

[View in documentation](modular_data2vec_text.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...els.to(logits.device)              if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modular_data2vec_text.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_data2vec_text.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...del(config, add_pooling_layer=False)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modular_data2vec_text.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modular_data2vec_text.py_docs.md)

### `return_dict`

Occurrences: 6

Context: ...       cache_position=cache_position,             return_dict=True,             **kwargs,         )          hi...

[View in documentation](modular_data2vec_text.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...  >>> inputs = tokenizer("Hello, my dog is cute", return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modular_data2vec_text.py_docs.md)

### `sequence_length`

Occurrences: 7

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_data2vec_text.py_docs.md)

### `sequence_output`

Occurrences: 10

Context: ...ict=True,             **kwargs,         )         sequence_output = outputs[0]         prediction_scores = self.lm_...

[View in documentation](modular_data2vec_text.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...lf):         return self.lm_head.decoder      def set_output_embeddings(self, new_embeddings):         self.lm_head.decod...

[View in documentation](modular_data2vec_text.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modular_data2vec_text.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_data2vec_text.py_docs.md)

### `start_logits`

Occurrences: 7

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modular_data2vec_text.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modular_data2vec_text.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modular_data2vec_text.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...onfig     base_model_prefix = "data2vec_text"     supports_gradient_checkpointing = True     _no_split_modules = ["Data2VecTextForT...

[View in documentation](modular_data2vec_text.py_docs.md)

### `token_type_ids`

Occurrences: 21

Context: ...mask: Optional[torch.FloatTensor] = None,         token_type_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modular_data2vec_text.py_docs.md)

### `torch`

Occurrences: 59

Context: ...l."""  from typing import Optional, Union  import torch import torch.nn as nn from torch.nn import BCEWit...

[View in documentation](modular_data2vec_text.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...yping import Optional, Union  import torch import torch.nn as nn from torch.nn import BCEWithLogitsLoss, Cro...

[View in documentation](modular_data2vec_text.py_docs.md)

### `total_loss`

Occurrences: 3

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modular_data2vec_text.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Example:          ```python         >>> from transformers import AutoTokenizer, Data2VecTextForCausalLM, Da...

[View in documentation](modular_data2vec_text.py_docs.md)

### `typing`

Occurrences: 1

Context: ... License. """PyTorch Data2VecText model."""  from typing import Optional, Union  import torch import torch...

[View in documentation](modular_data2vec_text.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...[tuple[tuple[torch.FloatTensor]]] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_data2vec_text.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...s should be in             `[-100, 0, ..., config.vocab_size]` (see `input_ids` docstring) Tokens with indices...

[View in documentation](modular_data2vec_text.py_docs.md)

### `word_embeddings`

Occurrences: 2

Context: ...m_head.decoder.weight": "data2vec_text.embeddings.word_embeddings.weight",         "lm_head.decoder.bias": "lm_head...

[View in documentation](modular_data2vec_text.py_docs.md)

