# Keywords: modular_xlm_roberta_xl.py

**File**: `src/transformers/models/xlm_roberta_xl/modular_xlm_roberta_xl.py`
**Keywords extracted**: 163

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 3

Context: ...   ```python         >>> from transformers import AutoTokenizer, RobertaForCausalLM, RobertaConfig         >>> im...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ... torch import torch.nn as nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations i...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...rationMixin from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 2

Context: ...   BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Maske...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `BertAttention`

Occurrences: 2

Context: ...turn_tuple from ..bert.modeling_bert import (     BertAttention,     BertCrossAttention,     BertLayer,     BertM...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `BertCrossAttention`

Occurrences: 2

Context: ...ert.modeling_bert import (     BertAttention,     BertCrossAttention,     BertLayer,     BertModel,     BertSelfAttent...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `BertLayer`

Occurrences: 2

Context: ... (     BertAttention,     BertCrossAttention,     BertLayer,     BertModel,     BertSelfAttention, ) from ..r...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `BertModel`

Occurrences: 2

Context: ...ntion,     BertCrossAttention,     BertLayer,     BertModel,     BertSelfAttention, ) from ..roberta.modeling...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `BertSelfAttention`

Occurrences: 2

Context: ...CrossAttention,     BertLayer,     BertModel,     BertSelfAttention, ) from ..roberta.modeling_roberta import (     R...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...ctivations import gelu from ...cache_utils import Cache from ...generation import GenerationMixin from .....

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 6

Context: ....nn as nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations import gelu from .....

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `FloatTensor`

Occurrences: 25

Context: ...or] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past_key_values_length: int = 0,...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ache_utils import Cache from ...generation import GenerationMixin from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ... 2018 The Google AI Language Team Authors and The HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `LayerNorm`

Occurrences: 10

Context: ...        super().__init__(config)         del self.LayerNorm      def forward(         self,         input_ids...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `LongTensor`

Occurrences: 36

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([XLMRobertaXLLayer(config, layer_idx=i) for i in ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...utputWithCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `Optional`

Occurrences: 60

Context: ... XLM RoBERTa xl,xxl model."""  from typing import Optional, Union  import torch import torch.nn as nn from t...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...tained using [`AutoTokenizer`]. See             [`PreTrainedTokenizer.encode`] and [`PreTrainedTokenizer.__call__`] for...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch XLM RoBERTa xl,xxl model."""  from typing import ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `RobertaClassificationHead`

Occurrences: 2

Context: ...n, ) from ..roberta.modeling_roberta import (     RobertaClassificationHead,     RobertaEmbeddings,     RobertaPreTrainedMode...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `RobertaConfig`

Occurrences: 2

Context: ...formers import AutoTokenizer, RobertaForCausalLM, RobertaConfig         >>> import torch          >>> tokenizer =...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `RobertaEmbeddings`

Occurrences: 2

Context: ...berta import (     RobertaClassificationHead,     RobertaEmbeddings,     RobertaPreTrainedModel, )   logger = logging...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `RobertaPreTrainedModel`

Occurrences: 2

Context: ...rtaClassificationHead,     RobertaEmbeddings,     RobertaPreTrainedModel, )   logger = logging.get_logger(__name__)   clas...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...processing_...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...processing_utils import Unpack from .....

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `TransformersKwargs`

Occurrences: 9

Context: ...ocessing_utils import Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic im...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `Unpack`

Occurrences: 9

Context: ...assifierOutput, ) from ...processing_utils import Unpack from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `XLMRobertaXLAttention`

Occurrences: 1

Context: ...input_tensor         return hidden_states   class XLMRobertaXLAttention(BertAttention):     def __init__(self, config, is...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `XLMRobertaXLClassificationHead`

Occurrences: 2

Context: ...    x = self.decoder(x)          return x   class XLMRobertaXLClassificationHead(RobertaClassificationHead):     pass   @auto_docs...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `XLMRobertaXLCrossAttention`

Occurrences: 1

Context: ...elfAttention(BertSelfAttention):     pass   class XLMRobertaXLCrossAttention(BertCrossAttention):     pass   class XLMRobertaX...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `XLMRobertaXLEmbeddings`

Occurrences: 1

Context: ...)   logger = logging.get_logger(__name__)   class XLMRobertaXLEmbeddings(RobertaEmbeddings):     def __init__(self, config...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `XLMRobertaXLEncoder`

Occurrences: 1

Context: ...ntion_output)         return layer_output   class XLMRobertaXLEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `XLMRobertaXLForCausalLM`

Occurrences: 2

Context: ... head on top for CLM fine-tuning.     """ ) class XLMRobertaXLForCausalLM(XLMRobertaXLPreTrainedModel, GenerationMixin):   ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `XLMRobertaXLForMaskedLM`

Occurrences: 2

Context: ...oss_attentions,         )   @auto_docstring class XLMRobertaXLForMaskedLM(XLMRobertaXLPreTrainedModel):     _tied_weights_k...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `XLMRobertaXLForMultipleChoice`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class XLMRobertaXLForMultipleChoice(XLMRobertaXLPreTrainedModel):     def __init__(se...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `XLMRobertaXLForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class XLMRobertaXLForQuestionAnswering(XLMRobertaXLPreTrainedModel):     def __init__(se...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `XLMRobertaXLForSequenceClassification`

Occurrences: 2

Context: ...oled output) e.g. for GLUE tasks.     """ ) class XLMRobertaXLForSequenceClassification(XLMRobertaXLPreTrainedModel):     def __init__(se...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `XLMRobertaXLForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class XLMRobertaXLForTokenClassification(XLMRobertaXLPreTrainedModel):     def __init__(se...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `XLMRobertaXLLMHead`

Occurrences: 3

Context: ...ss XLMRobertaXLModel(BertModel):     pass   class XLMRobertaXLLMHead(nn.Module):     """XLM-RoBERTa-XL Head for masked...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `XLMRobertaXLLayer`

Occurrences: 2

Context: ...input_tensor         return hidden_states   class XLMRobertaXLLayer(BertLayer):     def __init__(self, config, layer_...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `XLMRobertaXLModel`

Occurrences: 8

Context: ...Model):     base_model_prefix = "roberta"   class XLMRobertaXLModel(BertModel):     pass   class XLMRobertaXLLMHead(n...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `XLMRobertaXLOutput`

Occurrences: 1

Context: ...    return attention_output, attn_weights   class XLMRobertaXLOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `XLMRobertaXLPreTrainedModel`

Occurrences: 8

Context: ...ache else None,         )   @auto_docstring class XLMRobertaXLPreTrainedModel(RobertaPreTrainedModel):     base_model_prefix = ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `XLMRobertaXLSelfAttention`

Occurrences: 1

Context: ...out(embeddings)         return embeddings   class XLMRobertaXLSelfAttention(BertSelfAttention):     pass   class XLMRobertaXL...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `XLMRobertaXLSelfOutput`

Occurrences: 1

Context: ...ssAttention(BertCrossAttention):     pass   class XLMRobertaXLSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `__init__`

Occurrences: 26

Context: ...LMRobertaXLEmbeddings(RobertaEmbeddings):     def __init__(self, config):         super().__init__(config)  ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `active_labels`

Occurrences: 2

Context: ... logits.view(-1, self.num_labels)                 active_labels = torch.where(                     active_loss, l...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `active_logits`

Occurrences: 2

Context: ...ss = attention_mask.view(-1) == 1                 active_logits = logits.view(-1, self.num_labels)               ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `active_loss`

Occurrences: 2

Context: ...   if attention_mask is not None:                 active_loss = attention_mask.view(-1) == 1                 ac...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `add_pooling_layer`

Occurrences: 5

Context: ...         self.roberta = XLMRobertaXLModel(config, add_pooling_layer=False)         self.lm_head = XLMRobertaXLLMHead(...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `attention_mask`

Occurrences: 29

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `attention_output`

Occurrences: 7

Context: ...oss_attention else encoder_attention_mask         attention_output, attn_weights = self.self(             intermedia...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `attn_weights`

Occurrences: 2

Context: ... encoder_attention_mask         attention_output, attn_weights = self.self(             intermediate,           ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `auto_docstring`

Occurrences: 14

Context: ...t Unpack from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic import can_return_...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...rtaXLPreTrainedModel(RobertaPreTrainedModel):     base_model_prefix = "roberta"   class XLMRobertaXLModel(BertModel):...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ... input_shape = inputs_embeds.size()[:-1]          batch_size, seq_length = input_shape          # Setting the ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 4

Context: ...== effective bsz (input_shape[0])                 buffered_token_type_ids = self.token_type_ids.expand(position_ids.shape[0...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `cache_position`

Occurrences: 9

Context: ...[tuple[tuple[torch.FloatTensor]]] = None,         cache_position: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ... MSELoss  from ...activations import gelu from ...cache_utils import Cache from ...generation import Generation...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `can_return_tuple`

Occurrences: 7

Context: ...o_docstring, logging from ...utils.generic import can_return_tuple from ..bert.modeling_bert import (     BertAttent...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `classifier_dropout`

Occurrences: 4

Context: ...aXLModel(config, add_pooling_layer=False)         classifier_dropout = (             config.classifier_dropout if conf...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 1

Context: ...emain padded.                 position_ids = self.create_position_ids_from_input_ids(                     input_ids, self.padding_idx,...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 1

Context: ...        else:                 position_ids = self.create_position_ids_from_inputs_embeds(inputs_embeds, self.padding_idx)          if inpu...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `cross_attentions`

Occurrences: 2

Context: ...       attentions=outputs.attentions,             cross_attentions=outputs.cross_attentions,         )   @auto_docst...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ssificationHead):     pass   @auto_docstring(     custom_intro="""     XLM-RoBERTa-XL Model with a `language mod...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `encoder_attention_mask`

Occurrences: 11

Context: ...ates: Optional[torch.FloatTensor] = None,         encoder_attention_mask: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `encoder_hidden_states`

Occurrences: 11

Context: ...mask: Optional[torch.FloatTensor] = None,         encoder_hidden_states: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `end_logits`

Occurrences: 6

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `feed_forward_chunk`

Occurrences: 1

Context: ....hidden_size, eps=config.layer_norm_eps)      def feed_forward_chunk(self, attention_output):         intermediate_out...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `flat_attention_mask`

Occurrences: 2

Context: ...) if token_type_ids is not None else None         flat_attention_mask = attention_mask.view(-1, attention_mask.size(-1)...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `flat_input_ids`

Occurrences: 2

Context: ... is not None else inputs_embeds.shape[1]          flat_input_ids = input_ids.view(-1, input_ids.size(-1)) if input...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `flat_inputs_embeds`

Occurrences: 2

Context: ...) if attention_mask is not None else None         flat_inputs_embeds = (             inputs_embeds.view(-1, inputs_emb...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `flat_position_ids`

Occurrences: 2

Context: ...e(-1)) if input_ids is not None else None         flat_position_ids = position_ids.view(-1, position_ids.size(-1)) if...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `flat_token_type_ids`

Occurrences: 2

Context: ...1)) if position_ids is not None else None         flat_token_type_ids = token_type_ids.view(-1, token_type_ids.size(-1)...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `forward`

Occurrences: 12

Context: ...nit__(config)         del self.LayerNorm      def forward(         self,         input_ids: Optional[torch....

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("FacebookAI/roberta-base")         >>> config = R...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `gelu`

Occurrences: 2

Context: ...sEntropyLoss, MSELoss  from ...activations import gelu from ...cache_utils import Cache from ...generati...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...     RobertaPreTrainedModel, )   logger = logging.get_logger(__name__)   class XLMRobertaXLEmbeddings(RobertaE...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...LMHead(config)          self.post_init()      def get_output_embeddings(self):         return self.lm_head.decoder      d...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...en_size)         self.dropout = nn.Dropout(config.hidden_dropout_prob)      def forward(self, hidden_states: torch.Tens...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `hidden_size`

Occurrences: 14

Context: ....__init__()         self.dense = nn.Linear(config.hidden_size, config.hidden_size)         self.dropout = nn.Dr...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `hidden_states`

Occurrences: 37

Context: ...onfig.hidden_dropout_prob)      def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> tor...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `ignore_index`

Occurrences: 2

Context: ...tive_loss, labels.view(-1), torch.tensor(loss_fct.ignore_index).type_as(labels)                 )               ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `input_ids`

Occurrences: 28

Context: ...LayerNorm      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         token...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `input_shape`

Occurrences: 5

Context: ...x)          if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `inputs_embeds`

Occurrences: 29

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `intermediate_output`

Occurrences: 4

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.LayerNorm(attention_output)         interm...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `intermediate_size`

Occurrences: 1

Context: ....__init__()         self.dense = nn.Linear(config.intermediate_size, config.hidden_size)      def forward(self, hidde...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `is_causal`

Occurrences: 2

Context: ...on(BertAttention):     def __init__(self, config, is_causal=False, layer_idx=None, is_cross_attention=False):...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `is_cross_attention`

Occurrences: 3

Context: ...__(self, config, is_causal=False, layer_idx=None, is_cross_attention=False):         super().__init__(config, is_causa...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `is_decoder`

Occurrences: 5

Context: ...  super().__init__(config)          if not config.is_decoder:             logger.warning("If you want to use `...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `layer_idx`

Occurrences: 5

Context: ...:     def __init__(self, config, is_causal=False, layer_idx=None, is_cross_attention=False):         super()....

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...OutputWithPastAndCrossAttentions]:         for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)      def forward(         self,         hidden_s...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `layer_output`

Occurrences: 2

Context: ... = self.intermediate(intermediate_output)         layer_output = self.output(intermediate_output, attention_outp...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `lm_head`

Occurrences: 16

Context: ...rationMixin):     _tied_weights_keys = {         "lm_head.decoder.weight": "roberta.embeddings.word_embeddi...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `loss_fct`

Occurrences: 18

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             masked_lm_loss =...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `masked_lm_loss`

Occurrences: 3

Context: ...n_scores = self.lm_head(sequence_output)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...gs. Selected in the range `[0,             config.max_position_embeddings - 1]`. [What are position IDs?](../glossary#posit...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...utils.generic import can_return_tuple from ..bert.modeling_bert import (     BertAttention,     BertCrossAttentio...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `modeling_roberta`

Occurrences: 1

Context: ...ertModel,     BertSelfAttention, ) from ..roberta.modeling_roberta import (     RobertaClassificationHead,     Rober...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `new_embeddings`

Occurrences: 6

Context: ...head.decoder      def set_output_embeddings(self, new_embeddings):         self.lm_head.decoder = new_embeddings  ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `num_choices`

Occurrences: 8

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...LLayer(config, layer_idx=i) for i in range(config.num_hidden_layers)])         self.LayerNorm = nn.LayerNorm(config.h...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.config = config ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `padding_idx`

Occurrences: 2

Context: ...om_input_ids(                     input_ids, self.padding_idx, past_key_values_length                 )        ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `past_key_values`

Occurrences: 13

Context: ...mask: Optional[torch.FloatTensor] = None,         past_key_values: Optional[tuple[tuple[torch.FloatTensor]]] = None...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `past_key_values_length`

Occurrences: 2

Context: ...beds: Optional[torch.FloatTensor] = None,         past_key_values_length: int = 0,     ) -> torch.Tensor:         if posit...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `pooled_output`

Occurrences: 4

Context: ...ict=True,             **kwargs,         )         pooled_output = outputs[1]          pooled_output = self.dropou...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `position_embeddings`

Occurrences: 3

Context: ... = inputs_embeds + token_type_embeddings          position_embeddings = self.position_embeddings(position_ids)         ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `position_ids`

Occurrences: 29

Context: ...e_ids: Optional[torch.LongTensor] = None,         position_ids: Optional[torch.LongTensor] = None,         input...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...m_head = XLMRobertaXLLMHead(config)          self.post_init()      def get_output_embeddings(self):         r...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `prediction_logits`

Occurrences: 1

Context: ...        >>> outputs = model(**inputs)         >>> prediction_logits = outputs.logits         ```         """         ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `prediction_scores`

Occurrences: 3

Context: ...   )         sequence_output = outputs[0]         prediction_scores = self.lm_head(sequence_output)          masked_l...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...processing_utils import Unpack from ...utils import TransformersKw...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...del(config, add_pooling_layer=False)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `reshaped_logits`

Occurrences: 3

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `return_dict`

Occurrences: 5

Context: ...ttention_mask=encoder_attention_mask,             return_dict=True,             **kwargs,         )         seq...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...  >>> inputs = tokenizer("Hello, my dog is cute", return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `self_attn_layer_norm`

Occurrences: 2

Context: ...tention)         del self.LayerNorm          self.self_attn_layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ... = inputs_embeds.size()[:-1]          batch_size, seq_length = input_shape          # Setting the token_type_i...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `sequence_length`

Occurrences: 7

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `sequence_output`

Occurrences: 10

Context: ...ict=True,             **kwargs,         )         sequence_output = outputs[0]         prediction_scores = self.lm_...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...lf):         return self.lm_head.decoder      def set_output_embeddings(self, new_embeddings):         self.lm_head.decod...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `start_logits`

Occurrences: 7

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `token_type_embeddings`

Occurrences: 3

Context: ..._embeds = self.word_embeddings(input_ids)         token_type_embeddings = self.token_type_embeddings(token_type_ids)     ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `token_type_ids`

Occurrences: 30

Context: ...t_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `torch`

Occurrences: 86

Context: ...l."""  from typing import Optional, Union  import torch import torch.nn as nn from torch.nn import BCEWit...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...yping import Optional, Union  import torch import torch.nn as nn from torch.nn import BCEWithLogitsLoss, Cro...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `total_loss`

Occurrences: 3

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...     Example:          ```python         >>> from transformers import AutoTokenizer, RobertaForCausalLM, Roberta...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...els.view(-1), torch.tensor(loss_fct.ignore_index).type_as(labels)                 )                 loss = ...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `typing`

Occurrences: 1

Context: ...se. """PyTorch XLM RoBERTa xl,xxl model."""  from typing import Optional, Union  import torch import torch...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `use_cache`

Occurrences: 6

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...lf.decoder = nn.Linear(config.hidden_size, config.vocab_size)         self.bias = nn.Parameter(torch.zeros(con...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

### `word_embeddings`

Occurrences: 3

Context: ..._embeds is None:             inputs_embeds = self.word_embeddings(input_ids)         token_type_embeddings = self.t...

[View in documentation](modular_xlm_roberta_xl.py_docs.md)

