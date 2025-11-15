# Keywords: modular_ernie.py

**File**: `src/transformers/models/ernie/modular_ernie.py`
**Keywords extracted**: 172

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 5

Context: ...   ```python         >>> from transformers import AutoTokenizer, ErnieForPreTraining         >>> import torch    ...

[View in documentation](modular_ernie.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ... torch import torch.nn as nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modular_ernie.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 4

Context: ...causal_mask from ...modeling_outputs import (     BaseModelOutputWithPoolingAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Maske...

[View in documentation](modular_ernie.py_docs.md)

### `BertCrossAttention`

Occurrences: 2

Context: ...del_inputs from ..bert.modeling_bert import (     BertCrossAttention,     BertEmbeddings,     BertEncoder,     BertFor...

[View in documentation](modular_ernie.py_docs.md)

### `BertEmbeddings`

Occurrences: 2

Context: ...odeling_bert import (     BertCrossAttention,     BertEmbeddings,     BertEncoder,     BertForMaskedLM,     BertFo...

[View in documentation](modular_ernie.py_docs.md)

### `BertEncoder`

Occurrences: 2

Context: ...(     BertCrossAttention,     BertEmbeddings,     BertEncoder,     BertForMaskedLM,     BertForMultipleChoice, ...

[View in documentation](modular_ernie.py_docs.md)

### `BertForMultipleChoice`

Occurrences: 2

Context: ...ddings,     BertEncoder,     BertForMaskedLM,     BertForMultipleChoice,     BertForNextSentencePrediction,     BertForPr...

[View in documentation](modular_ernie.py_docs.md)

### `BertForNextSentencePrediction`

Occurrences: 2

Context: ...  BertForMaskedLM,     BertForMultipleChoice,     BertForNextSentencePrediction,     BertForPreTraining,     BertForPreTrainingOu...

[View in documentation](modular_ernie.py_docs.md)

### `BertForPreTraining`

Occurrences: 2

Context: ...pleChoice,     BertForNextSentencePrediction,     BertForPreTraining,     BertForPreTrainingOutput,     BertForQuestio...

[View in documentation](modular_ernie.py_docs.md)

### `BertForPreTrainingOutput`

Occurrences: 2

Context: ...xtSentencePrediction,     BertForPreTraining,     BertForPreTrainingOutput,     BertForQuestionAnswering,     BertForSequenc...

[View in documentation](modular_ernie.py_docs.md)

### `BertForQuestionAnswering`

Occurrences: 2

Context: ...ForPreTraining,     BertForPreTrainingOutput,     BertForQuestionAnswering,     BertForSequenceClassification,     BertForTo...

[View in documentation](modular_ernie.py_docs.md)

### `BertForSequenceClassification`

Occurrences: 2

Context: ...TrainingOutput,     BertForQuestionAnswering,     BertForSequenceClassification,     BertForTokenClassification,     BertLayer,  ...

[View in documentation](modular_ernie.py_docs.md)

### `BertForTokenClassification`

Occurrences: 2

Context: ...Answering,     BertForSequenceClassification,     BertForTokenClassification,     BertLayer,     BertLMHeadModel,     BertLMPr...

[View in documentation](modular_ernie.py_docs.md)

### `BertLayer`

Occurrences: 2

Context: ...assification,     BertForTokenClassification,     BertLayer,     BertLMHeadModel,     BertLMPredictionHead,  ...

[View in documentation](modular_ernie.py_docs.md)

### `BertModel`

Occurrences: 3

Context: ...   BertLMHeadModel,     BertLMPredictionHead,     BertModel,     BertPooler,     BertSelfAttention, ) from .c...

[View in documentation](modular_ernie.py_docs.md)

### `BertPooler`

Occurrences: 2

Context: ...del,     BertLMPredictionHead,     BertModel,     BertPooler,     BertSelfAttention, ) from .configuration_ern...

[View in documentation](modular_ernie.py_docs.md)

### `BertSelfAttention`

Occurrences: 2

Context: ...redictionHead,     BertModel,     BertPooler,     BertSelfAttention, ) from .configuration_ernie import ErnieConfig  ...

[View in documentation](modular_ernie.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...initialization as init from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...maskin...

[View in documentation](modular_ernie.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 8

Context: ....nn as nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modular_ernie.py_docs.md)

### `DynamicCache`

Occurrences: 4

Context: ...ization as init from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...masking_utils import...

[View in documentation](modular_ernie.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 2

Context: ...t from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...masking_utils import create_bidirectional...

[View in documentation](modular_ernie.py_docs.md)

### `ErnieConfig`

Occurrences: 2

Context: ...SelfAttention, ) from .configuration_ernie import ErnieConfig   logger = logging.get_logger(__name__)   class E...

[View in documentation](modular_ernie.py_docs.md)

### `ErnieCrossAttention`

Occurrences: 2

Context: ...elfAttention(BertSelfAttention):     pass   class ErnieCrossAttention(BertCrossAttention):     pass   class ErnieLayer(...

[View in documentation](modular_ernie.py_docs.md)

### `ErnieEmbeddings`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class ErnieEmbeddings(BertEmbeddings):     """Construct the embeddings ...

[View in documentation](modular_ernie.py_docs.md)

### `ErnieEncoder`

Occurrences: 2

Context: ...ctionHead(BertLMPredictionHead):     pass   class ErnieEncoder(BertEncoder):     pass   @auto_docstring class Er...

[View in documentation](modular_ernie.py_docs.md)

### `ErnieForCausalLM`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class ErnieForCausalLM(BertLMHeadModel):     @can_return_tuple     @auto...

[View in documentation](modular_ernie.py_docs.md)

### `ErnieForMaskedLM`

Occurrences: 2

Context: ...tions=outputs.cross_attentions,         )   class ErnieForMaskedLM(BertForMaskedLM):     _tied_weights_keys = {     ...

[View in documentation](modular_ernie.py_docs.md)

### `ErnieForMultipleChoice`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class ErnieForMultipleChoice(BertForMultipleChoice):     @can_return_tuple    ...

[View in documentation](modular_ernie.py_docs.md)

### `ErnieForNextSentencePrediction`

Occurrences: 4

Context: ... attentions=outputs.attentions,         )   class ErnieForNextSentencePrediction(BertForNextSentencePrediction):     @can_return_t...

[View in documentation](modular_ernie.py_docs.md)

### `ErnieForPreTraining`

Occurrences: 4

Context: ...utput(BertForPreTrainingOutput):     pass   class ErnieForPreTraining(BertForPreTraining):     _tied_weights_keys = {  ...

[View in documentation](modular_ernie.py_docs.md)

### `ErnieForPreTrainingOutput`

Occurrences: 3

Context: ...rn attention_mask, encoder_attention_mask   class ErnieForPreTrainingOutput(BertForPreTrainingOutput):     pass   class Ernie...

[View in documentation](modular_ernie.py_docs.md)

### `ErnieForQuestionAnswering`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class ErnieForQuestionAnswering(BertForQuestionAnswering):     @can_return_tuple ...

[View in documentation](modular_ernie.py_docs.md)

### `ErnieForSequenceClassification`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class ErnieForSequenceClassification(BertForSequenceClassification):     @can_return_t...

[View in documentation](modular_ernie.py_docs.md)

### `ErnieForTokenClassification`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class ErnieForTokenClassification(BertForTokenClassification):     @can_return_tupl...

[View in documentation](modular_ernie.py_docs.md)

### `ErnieLMPredictionHead`

Occurrences: 2

Context: ...  class ErniePooler(BertPooler):     pass   class ErnieLMPredictionHead(BertLMPredictionHead):     pass   class ErnieEnco...

[View in documentation](modular_ernie.py_docs.md)

### `ErnieLayer`

Occurrences: 3

Context: ...ssAttention(BertCrossAttention):     pass   class ErnieLayer(BertLayer):     pass   class ErniePooler(BertPool...

[View in documentation](modular_ernie.py_docs.md)

### `ErnieModel`

Occurrences: 2

Context: ...ad):             init.zeros_(module.bias)   class ErnieModel(BertModel):     _no_split_modules = ["ErnieLayer"...

[View in documentation](modular_ernie.py_docs.md)

### `ErniePooler`

Occurrences: 2

Context: ...s   class ErnieLayer(BertLayer):     pass   class ErniePooler(BertPooler):     pass   class ErnieLMPredictionHe...

[View in documentation](modular_ernie.py_docs.md)

### `ErniePreTrainedModel`

Occurrences: 2

Context: ...er(BertEncoder):     pass   @auto_docstring class ErniePreTrainedModel(PreTrainedModel):     config_class = ErnieConfig ...

[View in documentation](modular_ernie.py_docs.md)

### `ErnieSelfAttention`

Occurrences: 2

Context: ...out(embeddings)         return embeddings   class ErnieSelfAttention(BertSelfAttention):     pass   class ErnieCrossAt...

[View in documentation](modular_ernie.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...or] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past_key_values_length: int = 0,...

[View in documentation](modular_ernie.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...            " `labels` instead.",                 FutureWarning,             )             labels = kwargs.pop("n...

[View in documentation](modular_ernie.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modular_ernie.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...= task_type_embeddings          embeddings = self.LayerNorm(embeddings)         embeddings = self.dropout(emb...

[View in documentation](modular_ernie.py_docs.md)

### `LongTensor`

Occurrences: 25

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modular_ernie.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...utputWithCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutput,     NextSentencePredictorOutput,     QuestionAns...

[View in documentation](modular_ernie.py_docs.md)

### `NextSentencePredictorOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     NextSentencePredictorOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modular_ernie.py_docs.md)

### `Optional`

Occurrences: 82

Context: ...NIE model."""  import warnings from typing import Optional, Union  import torch import torch.nn as nn from t...

[View in documentation](modular_ernie.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modular_ernie.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modular_ernie.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch ERNIE model."""  import warnings from typing impo...

[View in documentation](modular_ernie.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...ModelOutput,     NextSentencePredictorOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modular_ernie.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...ctorOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modular_ernie.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modular_ernie.py_docs.md)

### `TransformersKwargs`

Occurrences: 10

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic im...

[View in documentation](modular_ernie.py_docs.md)

### `Unpack`

Occurrences: 10

Context: ...t PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_ernie.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... and inputs_embeds is not None:             raise ValueError("You cannot specify both input_ids and inputs_emb...

[View in documentation](modular_ernie.py_docs.md)

### `__init__`

Occurrences: 4

Context: ..., position and token_type embeddings."""      def __init__(self, config):         super().__init__(config)  ...

[View in documentation](modular_ernie.py_docs.md)

### `_create_attention_masks`

Occurrences: 3

Context: ...    attention_mask, encoder_attention_mask = self._create_attention_masks(             attention_mask=attention_mask,      ...

[View in documentation](modular_ernie.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...ossAttention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modular_ernie.py_docs.md)

### `add_pooling_layer`

Occurrences: 2

Context: ... = ["ErnieLayer"]      def __init__(self, config, add_pooling_layer=True):         super().__init__(self, config)    ...

[View in documentation](modular_ernie.py_docs.md)

### `attention_mask`

Occurrences: 44

Context: ...input_ids: Optional[torch.Tensor] = None,         attention_mask: Optional[torch.Tensor] = None,         token_typ...

[View in documentation](modular_ernie.py_docs.md)

### `auto_docstring`

Occurrences: 11

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic import can_return_...

[View in documentation](modular_ernie.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...TrainedModel):     config_class = ErnieConfig     base_model_prefix = "ernie"     supports_gradient_checkpointing = T...

[View in documentation](modular_ernie.py_docs.md)

### `batch_size`

Occurrences: 24

Context: ... input_shape = inputs_embeds.size()[:-1]          batch_size, seq_length = input_shape          if position_id...

[View in documentation](modular_ernie.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 4

Context: ...== effective bsz (input_shape[0])                 buffered_token_type_ids = self.token_type_ids.expand(position_ids.shape[0...

[View in documentation](modular_ernie.py_docs.md)

### `cache_position`

Occurrences: 13

Context: ...        use_cache: Optional[bool] = None,         cache_position: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modular_ernie.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...s  from ... import initialization as init from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modular_ernie.py_docs.md)

### `can_return_tuple`

Occurrences: 9

Context: ...o_docstring, logging from ...utils.generic import can_return_tuple, check_model_inputs from ..bert.modeling_bert imp...

[View in documentation](modular_ernie.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ng from ...utils.generic import can_return_tuple, check_model_inputs from ..bert.modeling_bert import (     BertCrossA...

[View in documentation](modular_ernie.py_docs.md)

### `config_class`

Occurrences: 1

Context: ... class ErniePreTrainedModel(PreTrainedModel):     config_class = ErnieConfig     base_model_prefix = "ernie"    ...

[View in documentation](modular_ernie.py_docs.md)

### `configuration_ernie`

Occurrences: 1

Context: ...l,     BertPooler,     BertSelfAttention, ) from .configuration_ernie import ErnieConfig   logger = logging.get_logger(...

[View in documentation](modular_ernie.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 3

Context: ... EncoderDecoderCache from ...masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_outputs impo...

[View in documentation](modular_ernie.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: .....masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modular_ernie.py_docs.md)

### `cross_attentions`

Occurrences: 3

Context: ...       "attentions": ErnieSelfAttention,         "cross_attentions": ErnieCrossAttention,     }      @torch.no_grad(...

[View in documentation](modular_ernie.py_docs.md)

### `embedding_output`

Occurrences: 8

Context: ...lues_length + seq_length, device=device)          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modular_ernie.py_docs.md)

### `encoder_attention_mask`

Occurrences: 17

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         past_key_...

[View in documentation](modular_ernie.py_docs.md)

### `encoder_hidden_states`

Occurrences: 15

Context: ...ts_embeds: Optional[torch.Tensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         encoder_a...

[View in documentation](modular_ernie.py_docs.md)

### `encoder_outputs`

Occurrences: 3

Context: ...st_key_values=past_key_values,         )          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modular_ernie.py_docs.md)

### `end_logits`

Occurrences: 6

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modular_ernie.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modular_ernie.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...positions: Optional[torch.Tensor] = None,         end_positions: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modular_ernie.py_docs.md)

### `forward`

Occurrences: 10

Context: ...ask_type_vocab_size, config.hidden_size)      def forward(         self,         input_ids: Optional[torch....

[View in documentation](modular_ernie.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("nghuyong/ernie-1.0-base-zh")         >>> model =...

[View in documentation](modular_ernie.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ation_ernie import ErnieConfig   logger = logging.get_logger(__name__)   class ErnieEmbeddings(BertEmbeddings)...

[View in documentation](modular_ernie.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modular_ernie.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...config)         self.config = config         self.gradient_checkpointing = False          self.embeddings = ErnieEmbedding...

[View in documentation](modular_ernie.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ... nn.Embedding(config.task_type_vocab_size, config.hidden_size)      def forward(         self,         input_id...

[View in documentation](modular_ernie.py_docs.md)

### `hidden_states`

Occurrences: 19

Context: ...ckend = True     _can_record_outputs = {         "hidden_states": ErnieLayer,         "attentions": ErnieSelfAtte...

[View in documentation](modular_ernie.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modular_ernie.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modular_ernie.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...cache_utils import Cache, Dynamic...

[View in documentation](modular_ernie.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...              config=self.config,                 input_embeds=embedding_output,                 attention_mask=...

[View in documentation](modular_ernie.py_docs.md)

### `input_ids`

Occurrences: 46

Context: ...den_size)      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         token...

[View in documentation](modular_ernie.py_docs.md)

### `input_shape`

Occurrences: 9

Context: ...or:         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modular_ernie.py_docs.md)

### `inputs_embeds`

Occurrences: 45

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modular_ernie.py_docs.md)

### `is_decoder`

Occurrences: 2

Context: ..._vocab_size-1]         """         if self.config.is_decoder:             use_cache = use_cache if use_cache i...

[View in documentation](modular_ernie.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ... encoder_hidden_states is not None or self.config.is_encoder_decoder                 else DynamicCache(config=self.con...

[View in documentation](modular_ernie.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...lOutputWithPoolingAndCrossAttentions(             last_hidden_state=sequence_output,             pooler_output=pooled...

[View in documentation](modular_ernie.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_ernie.py_docs.md)

### `loss_fct`

Occurrences: 21

Context: ... and next_sentence_label is not None:             loss_fct = CrossEntropyLoss()             masked_lm_loss =...

[View in documentation](modular_ernie.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modular_ernie.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...        loss_fct = CrossEntropyLoss()             masked_lm_loss = loss_fct(prediction_scores.view(-1, self.config...

[View in documentation](modular_ernie.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ... Cache, DynamicCache, EncoderDecoderCache from ...masking_utils import create_bidirectional_mask, create_causal_m...

[View in documentation](modular_ernie.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...gs. Selected in the range `[0,             config.max_position_embeddings - 1]`.              [What are position IDs?](../g...

[View in documentation](modular_ernie.py_docs.md)

### `modeling_bert`

Occurrences: 2

Context: ... can_return_tuple, check_model_inputs from ..bert.modeling_bert import (     BertCrossAttention,     BertEmbeddin...

[View in documentation](modular_ernie.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...te_bidirectional_mask, create_causal_mask from ...modeling_outputs import (     BaseModelOutputWithPoolingAndCrossAt...

[View in documentation](modular_ernie.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...processing_utils i...

[View in documentation](modular_ernie.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modular_ernie.py_docs.md)

### `next_sentence`

Occurrences: 2

Context: ...a restaurant, is presented unsliced."         >>> next_sentence = "The sky is blue due to the shorter wavelength ...

[View in documentation](modular_ernie.py_docs.md)

### `next_sentence_label`

Occurrences: 7

Context: ...   labels: Optional[torch.Tensor] = None,         next_sentence_label: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modular_ernie.py_docs.md)

### `next_sentence_loss`

Occurrences: 5

Context: ....config.vocab_size), labels.view(-1))             next_sentence_loss = loss_fct(seq_relationship_score.view(-1, 2), ne...

[View in documentation](modular_ernie.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...tentions": ErnieCrossAttention,     }      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modular_ernie.py_docs.md)

### `num_choices`

Occurrences: 9

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modular_ernie.py_docs.md)

### `num_labels`

Occurrences: 9

Context: ...Indices should be in `[0, ...,             config.num_labels - 1]`. If `config.num_labels == 1` a regression l...

[View in documentation](modular_ernie.py_docs.md)

### `past_key_values`

Occurrences: 19

Context: ...tion_mask: Optional[torch.Tensor] = None,         past_key_values: Optional[Cache] = None,         use_cache: Optio...

[View in documentation](modular_ernie.py_docs.md)

### `past_key_values_length`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         past_key_values_length: int = 0,     ) -> torch.Tensor:         if input...

[View in documentation](modular_ernie.py_docs.md)

### `pooled_output`

Occurrences: 14

Context: ...     sequence_output = encoder_outputs[0]         pooled_output = self.pooler(sequence_output) if self.pooler is ...

[View in documentation](modular_ernie.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             past_key_values=encode...

[View in documentation](modular_ernie.py_docs.md)

### `position_embeddings`

Occurrences: 3

Context: ... = inputs_embeds + token_type_embeddings          position_embeddings = self.position_embeddings(position_ids)         ...

[View in documentation](modular_ernie.py_docs.md)

### `position_ids`

Occurrences: 43

Context: ...e_ids: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.LongTensor] = None,         input...

[View in documentation](modular_ernie.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      @check_model_inputs()     @auto_docstring ...

[View in documentation](modular_ernie.py_docs.md)

### `prediction_logits`

Occurrences: 3

Context: ...       >>> outputs = model(**inputs)          >>> prediction_logits = outputs.prediction_logits         >>> seq_relat...

[View in documentation](modular_ernie.py_docs.md)

### `prediction_scores`

Occurrences: 6

Context: ...uence_output, pooled_output = outputs[:2]         prediction_scores, seq_relationship_score = self.cls(sequence_outpu...

[View in documentation](modular_ernie.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modular_ernie.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_ernie.py_docs.md)

### `qa_outputs`

Occurrences: 1

Context: ...quence_output = outputs[0]          logits = self.qa_outputs(sequence_output)         start_logits, end_logits...

[View in documentation](modular_ernie.py_docs.md)

### `reshaped_logits`

Occurrences: 3

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modular_ernie.py_docs.md)

### `return_dict`

Occurrences: 8

Context: ...         inputs_embeds=inputs_embeds,             return_dict=True,             **kwargs,         )          se...

[View in documentation](modular_ernie.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...  >>> inputs = tokenizer("Hello, my dog is cute", return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modular_ernie.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ... = inputs_embeds.size()[:-1]          batch_size, seq_length = input_shape          if position_ids is None:  ...

[View in documentation](modular_ernie.py_docs.md)

### `seq_relationship_logits`

Occurrences: 3

Context: ...on_logits = outputs.prediction_logits         >>> seq_relationship_logits = outputs.seq_relationship_logits         ```    ...

[View in documentation](modular_ernie.py_docs.md)

### `seq_relationship_score`

Occurrences: 3

Context: ...d_output = outputs[:2]         prediction_scores, seq_relationship_score = self.cls(sequence_output, pooled_output)       ...

[View in documentation](modular_ernie.py_docs.md)

### `seq_relationship_scores`

Occurrences: 3

Context: ...   )          pooled_output = outputs[1]          seq_relationship_scores = self.cls(pooled_output)          next_sentence_...

[View in documentation](modular_ernie.py_docs.md)

### `sequence_length`

Occurrences: 17

Context: ...pe_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Task type embedding i...

[View in documentation](modular_ernie.py_docs.md)

### `sequence_output`

Occurrences: 13

Context: ...tion_ids,             **kwargs,         )         sequence_output = encoder_outputs[0]         pooled_output = self...

[View in documentation](modular_ernie.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modular_ernie.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_ernie.py_docs.md)

### `start_logits`

Occurrences: 7

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modular_ernie.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modular_ernie.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...ts_embeds: Optional[torch.Tensor] = None,         start_positions: Optional[torch.Tensor] = None,         end_posit...

[View in documentation](modular_ernie.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...= ErnieConfig     base_model_prefix = "ernie"     supports_gradient_checkpointing = True     _supports_flash_attn = True     _suppo...

[View in documentation](modular_ernie.py_docs.md)

### `task_type_embeddings`

Occurrences: 4

Context: ...d         if config.use_task_id:             self.task_type_embeddings = nn.Embedding(config.task_type_vocab_size, confi...

[View in documentation](modular_ernie.py_docs.md)

### `task_type_id`

Occurrences: 19

Context: ... embeddings + position_embeddings          # add `task_type_id` for ERNIE model         if self.use_task_id:    ...

[View in documentation](modular_ernie.py_docs.md)

### `task_type_ids`

Occurrences: 40

Context: ...e_ids: Optional[torch.LongTensor] = None,         task_type_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modular_ernie.py_docs.md)

### `task_type_vocab_size`

Occurrences: 10

Context: ...  self.task_type_embeddings = nn.Embedding(config.task_type_vocab_size, config.hidden_size)      def forward(         se...

[View in documentation](modular_ernie.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modular_ernie.py_docs.md)

### `token_type_embeddings`

Occurrences: 3

Context: ..._embeds = self.word_embeddings(input_ids)         token_type_embeddings = self.token_type_embeddings(token_type_ids)     ...

[View in documentation](modular_ernie.py_docs.md)

### `token_type_ids`

Occurrences: 41

Context: ...t_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.LongTensor] = None,         task_...

[View in documentation](modular_ernie.py_docs.md)

### `torch`

Occurrences: 125

Context: ...rnings from typing import Optional, Union  import torch import torch.nn as nn from torch.nn import BCEWit...

[View in documentation](modular_ernie.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...yping import Optional, Union  import torch import torch.nn as nn from torch.nn import BCEWithLogitsLoss, Cro...

[View in documentation](modular_ernie.py_docs.md)

### `total_loss`

Occurrences: 6

Context: ...self.cls(sequence_output, pooled_output)          total_loss = None         if labels is not None and next_sen...

[View in documentation](modular_ernie.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...uts.past_key_values,         )      # Copied from transformers.models.bert.modeling_bert.BertModel._create_atten...

[View in documentation](modular_ernie.py_docs.md)

### `transformers.models.bert.modeling_bert.BertModel._create_attention_masks`

Occurrences: 1

Context: ...uts.past_key_values,         )      # Copied from transformers.models.bert.modeling_bert.BertModel._create_attention_masks     def _create_attention_masks(         self,   ...

[View in documentation](modular_ernie.py_docs.md)

### `typing`

Occurrences: 1

Context: ... """PyTorch ERNIE model."""  import warnings from typing import Optional, Union  import torch import torch...

[View in documentation](modular_ernie.py_docs.md)

### `use_cache`

Occurrences: 17

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_ernie.py_docs.md)

### `use_task_id`

Occurrences: 4

Context: ...):         super().__init__(config)          self.use_task_id = config.use_task_id         if config.use_task_i...

[View in documentation](modular_ernie.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...s should be in `[-100, 0, ...,             config.vocab_size]` (see `input_ids` docstring) Tokens with indices...

[View in documentation](modular_ernie.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modular_ernie.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache=True` is incompa...

[View in documentation](modular_ernie.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...r the License. """PyTorch ERNIE model."""  import warnings from typing import Optional, Union  import torch ...

[View in documentation](modular_ernie.py_docs.md)

### `word`

Occurrences: 11

Context: ...Embeddings):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modular_ernie.py_docs.md)

### `word_embeddings`

Occurrences: 3

Context: ..._embeds is None:             inputs_embeds = self.word_embeddings(input_ids)         token_type_embeddings = self.t...

[View in documentation](modular_ernie.py_docs.md)

