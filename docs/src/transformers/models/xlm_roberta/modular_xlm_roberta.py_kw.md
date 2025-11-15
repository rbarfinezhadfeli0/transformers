# Keywords: modular_xlm_roberta.py

**File**: `src/transformers/models/xlm_roberta/modular_xlm_roberta.py`
**Keywords extracted**: 105

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...mers import AutoTokenizer, XLMRobertaForCausalLM, AutoConfig         >>> import torch          >>> tokenizer =...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...   ```python         >>> from transformers import AutoTokenizer, XLMRobertaForCausalLM, AutoConfig         >>> im...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...ptional, Union  import torch from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...modeling_outp...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 2

Context: ...s, MSELoss  from ...modeling_outputs import (     BaseModelOutputWithPoolingAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Maske...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 6

Context: ...ort torch from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...modeling_outputs import (     B...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `FloatTensor`

Occurrences: 18

Context: ...r] = None,         attention_mask: Optional[torch.FloatTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...f-8 # Copyright 2019 Facebook AI Research and the HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `LongTensor`

Occurrences: 38

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.F...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...utputWithCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `Optional`

Occurrences: 44

Context: ...PyTorch XLM-RoBERTa model."""  from typing import Optional, Union  import torch from torch.nn import BCEWith...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch XLM-RoBERTa model."""  from typing import Optiona...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `RobertaForMultipleChoice`

Occurrences: 2

Context: ...  RobertaForCausalLM,     RobertaForMaskedLM,     RobertaForMultipleChoice,     RobertaForQuestionAnswering,     RobertaForS...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `RobertaForQuestionAnswering`

Occurrences: 2

Context: ...rtaForMaskedLM,     RobertaForMultipleChoice,     RobertaForQuestionAnswering,     RobertaForSequenceClassification,     Robert...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `RobertaForSequenceClassification`

Occurrences: 2

Context: ...tipleChoice,     RobertaForQuestionAnswering,     RobertaForSequenceClassification,     RobertaForTokenClassification,     RobertaMo...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `RobertaForTokenClassification`

Occurrences: 2

Context: ...wering,     RobertaForSequenceClassification,     RobertaForTokenClassification,     RobertaModel,     RobertaPreTrainedModel, ) ...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `RobertaModel`

Occurrences: 2

Context: ...ification,     RobertaForTokenClassification,     RobertaModel,     RobertaPreTrainedModel, )   @auto_docstring ...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `RobertaPreTrainedModel`

Occurrences: 2

Context: ...ertaForTokenClassification,     RobertaModel,     RobertaPreTrainedModel, )   @auto_docstring class XLMRobertaPreTrainedMo...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...processing_...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...processing_utils import Unpack from .....

[View in documentation](modular_xlm_roberta.py_docs.md)

### `TransformersKwargs`

Occurrences: 7

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring from ...utils.generic import can_...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `Unpack`

Occurrences: 7

Context: ...assifierOutput, ) from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `XLMRobertaForCausalLM`

Occurrences: 4

Context: ... head on top for CLM fine-tuning.     """ ) class XLMRobertaForCausalLM(RobertaForCausalLM):     _tied_weights_keys = {  ...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `XLMRobertaForMaskedLM`

Occurrences: 2

Context: ...oss_attentions,         )   @auto_docstring class XLMRobertaForMaskedLM(RobertaForMaskedLM):     _tied_weights_keys = {  ...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `XLMRobertaForMultipleChoice`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class XLMRobertaForMultipleChoice(RobertaForMultipleChoice):     def __init__(self,...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `XLMRobertaForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class XLMRobertaForQuestionAnswering(RobertaForQuestionAnswering):     def __init__(se...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `XLMRobertaForSequenceClassification`

Occurrences: 2

Context: ...oled output) e.g. for GLUE tasks.     """ ) class XLMRobertaForSequenceClassification(RobertaForSequenceClassification):     def __init...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `XLMRobertaForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class XLMRobertaForTokenClassification(RobertaForTokenClassification):     def __init__(...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `XLMRobertaModel`

Occurrences: 8

Context: ..._model_prefix = "roberta"   @auto_docstring class XLMRobertaModel(RobertaModel):     pass   @auto_docstring(     cu...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `XLMRobertaPreTrainedModel`

Occurrences: 2

Context: ...RobertaPreTrainedModel, )   @auto_docstring class XLMRobertaPreTrainedModel(RobertaPreTrainedModel):     base_model_prefix = ...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `__init__`

Occurrences: 12

Context: ...ead.decoder.bias": "lm_head.bias",     }      def __init__(self, config):         super().__init__(config)  ...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `add_pooling_layer`

Occurrences: 6

Context: ...ta         self.roberta = XLMRobertaModel(config, add_pooling_layer=False)      @can_return_tuple     @auto_docstring...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `attention_mask`

Occurrences: 20

Context: ...t_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.FloatTensor] = None,         toke...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `auto_docstring`

Occurrences: 15

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring from ...utils.generic import can_return_tuple fro...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...bertaPreTrainedModel(RobertaPreTrainedModel):     base_model_prefix = "roberta"   @auto_docstring class XLMRobertaMod...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ...    token_type_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Segm...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `can_return_tuple`

Occurrences: 7

Context: ...args, auto_docstring from ...utils.generic import can_return_tuple from ..roberta.modeling_roberta import (     Robe...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `cross_attentions`

Occurrences: 2

Context: ...       attentions=outputs.attentions,             cross_attentions=outputs.cross_attentions,         )   @auto_docst...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...el(RobertaModel):     pass   @auto_docstring(     custom_intro="""     XLM-RoBERTa Model with a `language modeli...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `encoder_attention_mask`

Occurrences: 6

Context: ...ates: Optional[torch.FloatTensor] = None,         encoder_attention_mask: Optional[torch.FloatTensor] = None,         labe...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `encoder_hidden_states`

Occurrences: 6

Context: ...beds: Optional[torch.FloatTensor] = None,         encoder_hidden_states: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `end_logits`

Occurrences: 6

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `flat_attention_mask`

Occurrences: 2

Context: ...) if token_type_ids is not None else None         flat_attention_mask = attention_mask.view(-1, attention_mask.size(-1)...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `flat_input_ids`

Occurrences: 2

Context: ... is not None else inputs_embeds.shape[1]          flat_input_ids = input_ids.view(-1, input_ids.size(-1)) if input...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `flat_inputs_embeds`

Occurrences: 2

Context: ...) if attention_mask is not None else None         flat_inputs_embeds = (             inputs_embeds.view(-1, inputs_emb...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `flat_position_ids`

Occurrences: 2

Context: ...e(-1)) if input_ids is not None else None         flat_position_ids = position_ids.view(-1, position_ids.size(-1)) if...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `flat_token_type_ids`

Occurrences: 2

Context: ...1)) if position_ids is not None else None         flat_token_type_ids = token_type_ids.view(-1, token_type_ids.size(-1)...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `forward`

Occurrences: 6

Context: ...    @can_return_tuple     @auto_docstring     def forward(         self,         input_ids: Optional[torch....

[View in documentation](modular_xlm_roberta.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("FacebookAI/roberta-base")         >>> config = A...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...shape `(batch_size, num_choices, sequence_length, hidden_size)`, *optional*):             Optionally, instead o...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `hidden_states`

Occurrences: 14

Context: ...ct=True,             **kwargs,         )          hidden_states = outputs.last_hidden_state         # Only comput...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `input_ids`

Occurrences: 22

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         atten...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `inputs_embeds`

Occurrences: 23

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `is_decoder`

Occurrences: 1

Context: ...ned("FacebookAI/roberta-base")         >>> config.is_decoder = True         >>> model = XLMRobertaForCausalLM....

[View in documentation](modular_xlm_roberta.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...wargs,         )          hidden_states = outputs.last_hidden_state         # Only compute necessary logits, and do n...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `lm_head`

Occurrences: 8

Context: ...ForCausalLM):     _tied_weights_keys = {         "lm_head.decoder.weight": "roberta.embeddings.word_embeddi...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...        use_cache: Optional[bool] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `loss_fct`

Occurrences: 16

Context: ...= labels.to(prediction_scores.device)             loss_fct = CrossEntropyLoss()             masked_lm_loss =...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `masked_lm_loss`

Occurrences: 3

Context: ...n_scores = self.lm_head(sequence_output)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...gs. Selected in the range `[0,             config.max_position_embeddings - 1]`.              [What are position IDs?](../g...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...ithLogitsLoss, CrossEntropyLoss, MSELoss  from ...modeling_outputs import (     BaseModelOutputWithPoolingAndCrossAt...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `modeling_roberta`

Occurrences: 1

Context: ...ls.generic import can_return_tuple from ..roberta.modeling_roberta import (     RobertaForCausalLM,     RobertaForMa...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `num_choices`

Occurrences: 8

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `num_labels`

Occurrences: 9

Context: ...Indices should be in `[0, ...,             config.num_labels - 1]`. If `config.num_labels == 1` a regression l...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `past_key_values`

Occurrences: 5

Context: ...abels: Optional[torch.LongTensor] = None,         past_key_values: Optional[tuple[tuple[torch.FloatTensor]]] = None...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `pooled_output`

Occurrences: 4

Context: ...ict=True,             **kwargs,         )         pooled_output = outputs[1]          pooled_output = self.dropou...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `position_ids`

Occurrences: 21

Context: ...e_ids: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.LongTensor] = None,         input...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `prediction_logits`

Occurrences: 1

Context: ...       >>> outputs = model(**inputs)          >>> prediction_logits = outputs.logits         ```"""         if labels...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `prediction_scores`

Occurrences: 4

Context: ...   )         sequence_output = outputs[0]         prediction_scores = self.lm_head(sequence_output)          masked_l...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...bels.to(logits.device)             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `qa_outputs`

Occurrences: 1

Context: ...quence_output = outputs[0]          logits = self.qa_outputs(sequence_output)         start_logits, end_logits...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `return_dict`

Occurrences: 6

Context: ...ues,             use_cache=use_cache,             return_dict=True,             **kwargs,         )          hi...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...  >>> inputs = tokenizer("Hello, my dog is cute", return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `sequence_length`

Occurrences: 12

Context: ...pe_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Segment token indices...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `sequence_output`

Occurrences: 10

Context: ...ict=True,             **kwargs,         )         sequence_output = outputs[0]         prediction_scores = self.lm_...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `start_logits`

Occurrences: 7

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `token_type_ids`

Occurrences: 26

Context: ...mask: Optional[torch.FloatTensor] = None,         token_type_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `torch`

Occurrences: 68

Context: ...l."""  from typing import Optional, Union  import torch from torch.nn import BCEWithLogitsLoss, CrossEntr...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ... typing import Optional, Union  import torch from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `total_loss`

Occurrences: 3

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Example:          ```python         >>> from transformers import AutoTokenizer, XLMRobertaForCausalLM, Auto...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `type_vocab_size`

Occurrences: 12

Context: ... only be used when the model is initialized with `type_vocab_size` parameter with value             >= 2. All the v...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `typing`

Occurrences: 1

Context: ...e License. """PyTorch XLM-RoBERTa model."""  from typing import Optional, Union  import torch from torch.n...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `use_cache`

Occurrences: 4

Context: ...[tuple[tuple[torch.FloatTensor]]] = None,         use_cache: Optional[bool] = None,         logits_to_keep: U...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...s should be in             `[-100, 0, ..., config.vocab_size]` (see `input_ids` docstring) Tokens with indices...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `word_embeddings`

Occurrences: 2

Context: ...    "lm_head.decoder.weight": "roberta.embeddings.word_embeddings.weight",         "lm_head.decoder.bias": "lm_head...

[View in documentation](modular_xlm_roberta.py_docs.md)

### `xlm_roberta`

Occurrences: 6

Context: ...        super().__init__(config)         del self.xlm_roberta         self.roberta = XLMRobertaModel(config, ad...

[View in documentation](modular_xlm_roberta.py_docs.md)

