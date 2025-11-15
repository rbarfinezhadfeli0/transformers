# Keywords: modeling_mobilebert.py

**File**: `src/transformers/models/mobilebert/modeling_mobilebert.py`
**Keywords extracted**: 231

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...masking_utils import create_bidirectional...

[View in documentation](modeling_mobilebert.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `AutoTokenizer`

Occurrences: 5

Context: ...   ```python         >>> from transformers import AutoTokenizer, MobileBertForPreTraining         >>> import torc...

[View in documentation](modeling_mobilebert.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_mobilebert.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     MaskedLMOutp...

[View in documentation](modeling_mobilebert.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 3

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     MaskedLMOutput,     MultipleChoiceModelOutpu...

[View in documentation](modeling_mobilebert.py_docs.md)

### `BertForMultipleChoice`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertForMultipleChoice with Bert->MobileBert all-casing class MobileBert...

[View in documentation](modeling_mobilebert.py_docs.md)

### `BertForQuestionAnswering`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertForQuestionAnswering with Bert->MobileBert all-casing class MobileBert...

[View in documentation](modeling_mobilebert.py_docs.md)

### `BertForSequenceClassification`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertForSequenceClassification with Bert->MobileBert all-casing class MobileBert...

[View in documentation](modeling_mobilebert.py_docs.md)

### `BertForTokenClassification`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertForTokenClassification with Bert->MobileBert all-casing class MobileBert...

[View in documentation](modeling_mobilebert.py_docs.md)

### `Bottleneck`

Occurrences: 2

Context: ...m(layer_input)         return layer_input   class Bottleneck(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `BottleneckLayer`

Occurrences: 3

Context: ...ual_tensor_2)         return layer_output   class BottleneckLayer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...ARE.  import warnings from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_mobilebert.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 8

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `FFNLayer`

Occurrences: 2

Context: ...dual_tensor)         return layer_outputs   class FFNLayer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `FFNOutput`

Occurrences: 2

Context: ...idden_states, bottlenecked_hidden_states)   class FFNOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `FloatTensor`

Occurrences: 22

Context: ...or] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,     ) -> torch.Tensor:         if input_...

[View in documentation](modeling_mobilebert.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...            " `labels` instead.",                 FutureWarning,             )             labels = kwargs.pop("n...

[View in documentation](modeling_mobilebert.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...bidirectional_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_mobilebert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...c) 2020  The Google AI Language Team Authors, The HuggingFace Inc. team and github/lonePatient # # Permission i...

[View in documentation](modeling_mobilebert.py_docs.md)

### `LayerNorm`

Occurrences: 16

Context: ....weight + self.bias   NORM2FN = {"layer_norm": nn.LayerNorm, "no_norm": NoNorm}   class MobileBertEmbeddings(...

[View in documentation](modeling_mobilebert.py_docs.md)

### `LongTensor`

Occurrences: 30

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBert`

Occurrences: 7

Context: ...    )   @auto_docstring(     custom_intro="""     MobileBert Model with two heads on top as done during the pr...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertAttention`

Occurrences: 2

Context: ...dual_tensor)         return layer_outputs   class MobileBertAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertConfig`

Occurrences: 2

Context: ...odel_inputs from .configuration_mobilebert import MobileBertConfig   logger = logging.get_logger(__name__)   class N...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertEmbeddings`

Occurrences: 2

Context: ...r_norm": nn.LayerNorm, "no_norm": NoNorm}   class MobileBertEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertEncoder`

Occurrences: 2

Context: ...idden_states)         return layer_output   class MobileBertEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertForMaskedLM`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class MobileBertForMaskedLM(MobileBertPreTrainedModel):     _tied_weights_key...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertForMultipleChoice`

Occurrences: 2

Context: ...ipleChoice with Bert->MobileBert all-casing class MobileBertForMultipleChoice(MobileBertPreTrainedModel):     def __init__(self...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertForNextSentencePrediction`

Occurrences: 4

Context: ...on (classification)` head on top.     """ ) class MobileBertForNextSentencePrediction(MobileBertPreTrainedModel):     def __init__(self...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertForPreTraining`

Occurrences: 5

Context: ...string(     custom_intro="""     Output type of [`MobileBertForPreTraining`].     """ ) class MobileBertForPreTrainingOutput...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertForPreTrainingOutput`

Occurrences: 3

Context: ... of [`MobileBertForPreTraining`].     """ ) class MobileBertForPreTrainingOutput(ModelOutput):     r"""     loss (*optional*, retu...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertForQuestionAnswering`

Occurrences: 2

Context: ...nAnswering with Bert->MobileBert all-casing class MobileBertForQuestionAnswering(MobileBertPreTrainedModel):     def __init__(self...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertForSequenceClassification`

Occurrences: 2

Context: ...sification with Bert->MobileBert all-casing class MobileBertForSequenceClassification(MobileBertPreTrainedModel):     def __init__(self...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertForTokenClassification`

Occurrences: 2

Context: ...sification with Bert->MobileBert all-casing class MobileBertForTokenClassification(MobileBertPreTrainedModel):     def __init__(self...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertIntermediate`

Occurrences: 3

Context: ...    return attention_output, attn_weights   class MobileBertIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertLMPredictionHead`

Occurrences: 4

Context: ...dden_states)         return hidden_states   class MobileBertLMPredictionHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertLayer`

Occurrences: 4

Context: ...dden_states)         return layer_outputs   class MobileBertLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertModel`

Occurrences: 9

Context: ...orch.FloatTensor]] = None   @auto_docstring class MobileBertModel(MobileBertPreTrainedModel):     """     https://h...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertOnlyMLMHead`

Occurrences: 2

Context: ...decoder.bias         return hidden_states   class MobileBertOnlyMLMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertOnlyNSPHead`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class MobileBertOnlyNSPHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertOutput`

Occurrences: 2

Context: ...dual_tensor)         return layer_outputs   class MobileBertOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertPooler`

Occurrences: 2

Context: ...elOutput(last_hidden_state=hidden_states)   class MobileBertPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertPreTrainedModel`

Occurrences: 10

Context: ...s, seq_relationship_score   @auto_docstring class MobileBertPreTrainedModel(PreTrainedModel):     config: MobileBertConfig   ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertPreTrainingHeads`

Occurrences: 2

Context: ..._output)         return prediction_scores   class MobileBertPreTrainingHeads(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertPredictionHeadTransform`

Occurrences: 2

Context: ..._output)             return pooled_output   class MobileBertPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertSelfAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class MobileBertSelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MobileBertSelfOutput`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class MobileBertSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ocessing_utils import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging from...

[View in documentation](modeling_mobilebert.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...edforward_networks > 1:             self.ffn = nn.ModuleList([FFNLayer(config) for _ in range(config.num_feedf...

[View in documentation](modeling_mobilebert.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...seModelOutputWithPooling,     MaskedLMOutput,     MultipleChoiceModelOutput,     NextSentencePredictorOutput,     QuestionAns...

[View in documentation](modeling_mobilebert.py_docs.md)

### `NextSentencePredictorOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     NextSentencePredictorOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_mobilebert.py_docs.md)

### `NoNorm`

Occurrences: 3

Context: ...g   logger = logging.get_logger(__name__)   class NoNorm(nn.Module):     def __init__(self, feat_size, eps...

[View in documentation](modeling_mobilebert.py_docs.md)

### `Optional`

Occurrences: 67

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_mobilebert.py_docs.md)

### `OutputBottleneck`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class OutputBottleneck(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...ut...

[View in documentation](modeling_mobilebert.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_mobilebert.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...ModelOutput,     NextSentencePredictorOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_mobilebert.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...ctorOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_mobilebert.py_docs.md)

### `SoftMax`

Occurrences: 2

Context: ...ing head (scores for each vocabulary token before SoftMax).     seq_relationship_logits (`torch.FloatTensor...

[View in documentation](modeling_mobilebert.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_mobilebert.py_docs.md)

### `TransformersKwargs`

Occurrences: 14

Context: ...s import Unpack from ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging from ...utils.generic im...

[View in documentation](modeling_mobilebert.py_docs.md)

### `Unpack`

Occurrences: 14

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, TransformersKwa...

[View in documentation](modeling_mobilebert.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... ^ (inputs_embeds is not None):             raise ValueError("You must specify exactly one of input_ids or inp...

[View in documentation](modeling_mobilebert.py_docs.md)

### `__init__`

Occurrences: 56

Context: ...gger(__name__)   class NoNorm(nn.Module):     def __init__(self, feat_size, eps=None):         super().__ini...

[View in documentation](modeling_mobilebert.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...elfAttention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_mobilebert.py_docs.md)

### `add_pooling_layer`

Occurrences: 6

Context: ...004.02984     """      def __init__(self, config, add_pooling_layer=True):         r"""         add_pooling_layer (bo...

[View in documentation](modeling_mobilebert.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ....tensor(tokenizer.encode("Hello, my dog is cute", add_special_tokens=True)).unsqueeze(0)         >>> # Batch size 1   ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `all_head_size`

Occurrences: 4

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_mobilebert.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.true_hidden_size / config.num_attent...

[View in documentation](modeling_mobilebert.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...sor).view(*hidden_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_mobilebert.py_docs.md)

### `attention_mask`

Occurrences: 44

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_mobilebert.py_docs.md)

### `attention_output`

Occurrences: 9

Context: ...ersKwargs],     ) -> tuple[torch.Tensor]:         attention_output, attn_weights = self.self(             query_tens...

[View in documentation](modeling_mobilebert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...       )         self.dropout = nn.Dropout(config.attention_probs_dropout_prob)          self.is_causal = False      def forward...

[View in documentation](modeling_mobilebert.py_docs.md)

### `attn_output`

Occurrences: 8

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_mobilebert.py_docs.md)

### `attn_weights`

Occurrences: 13

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_mobilebert.py_docs.md)

### `auto_docstring`

Occurrences: 19

Context: ... ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging from ...utils.generic import can_return_...

[View in documentation](modeling_mobilebert.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...reTrainedModel):     config: MobileBertConfig     base_model_prefix = "mobilebert"     supports_gradient_checkpointin...

[View in documentation](modeling_mobilebert.py_docs.md)

### `batch_size`

Occurrences: 13

Context: ...prediction_logits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         P...

[View in documentation](modeling_mobilebert.py_docs.md)

### `bottlenecked_hidden_states`

Occurrences: 4

Context: ... this value passed through a bottleneck.          bottlenecked_hidden_states = self.input(hidden_states)         if self.use_b...

[View in documentation](modeling_mobilebert.py_docs.md)

### `can_return_tuple`

Occurrences: 8

Context: ...o_docstring, logging from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_mobileber...

[View in documentation](modeling_mobilebert.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ng from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_mobilebert import MobileBertC...

[View in documentation](modeling_mobilebert.py_docs.md)

### `classifier_activation`

Occurrences: 1

Context: ...er().__init__()         self.do_activate = config.classifier_activation         if self.do_activate:             self.den...

[View in documentation](modeling_mobilebert.py_docs.md)

### `classifier_dropout`

Occurrences: 12

Context: ...self.mobilebert = MobileBertModel(config)         classifier_dropout = (             config.classifier_dropout if conf...

[View in documentation](modeling_mobilebert.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...DEALINGS IN THE # SOFTWARE.  import warnings from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_mobilebert.py_docs.md)

### `configuration_mobilebert`

Occurrences: 1

Context: ...import can_return_tuple, check_model_inputs from .configuration_mobilebert import MobileBertConfig   logger = logging.get_lo...

[View in documentation](modeling_mobilebert.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 2

Context: ...ations import ACT2FN from ...masking_utils import create_bidirectional_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_mobilebert.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...s_(module.bias)   @dataclass @auto_docstring(     custom_intro="""     Output type of [`MobileBertForPreTraining...

[View in documentation](modeling_mobilebert.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...arnings from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_mobilebert.py_docs.md)

### `do_activate`

Occurrences: 3

Context: ... config):         super().__init__()         self.do_activate = config.classifier_activation         if self.do...

[View in documentation](modeling_mobilebert.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_mobilebert.py_docs.md)

### `embed_dim_multiplier`

Occurrences: 2

Context: ...fig.type_vocab_size, config.hidden_size)          embed_dim_multiplier = 3 if self.trigram_input else 1         embedded...

[View in documentation](modeling_mobilebert.py_docs.md)

### `embedded_input_size`

Occurrences: 2

Context: ...ltiplier = 3 if self.trigram_input else 1         embedded_input_size = self.embedding_size * embed_dim_multiplier     ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `embedding_output`

Occurrences: 3

Context: ...ctly one of input_ids or inputs_embeds")          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_mobilebert.py_docs.md)

### `embedding_size`

Occurrences: 7

Context: ...trigram_input = config.trigram_input         self.embedding_size = config.embedding_size         self.hidden_size ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `embedding_transformation`

Occurrences: 2

Context: ...mbedding_size * embed_dim_multiplier         self.embedding_transformation = nn.Linear(embedded_input_size, config.hidden_si...

[View in documentation](modeling_mobilebert.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ...attention_mask=attention_mask,         )          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `end_logits`

Occurrences: 6

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...positions: Optional[torch.Tensor] = None,         end_positions: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modeling_mobilebert.py_docs.md)

### `feat_size`

Occurrences: 3

Context: ...  class NoNorm(nn.Module):     def __init__(self, feat_size, eps=None):         super().__init__()         se...

[View in documentation](modeling_mobilebert.py_docs.md)

### `ffn_module`

Occurrences: 2

Context: ...lf.num_feedforward_networks != 1:             for ffn_module in self.ffn:                 attention_output = f...

[View in documentation](modeling_mobilebert.py_docs.md)

### `first_token_tensor`

Occurrences: 3

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         if not self.do_acti...

[View in documentation](modeling_mobilebert.py_docs.md)

### `forward`

Occurrences: 28

Context: ...ht = nn.Parameter(torch.ones(feat_size))      def forward(self, input_tensor: torch.Tensor) -> torch.Tensor...

[View in documentation](modeling_mobilebert.py_docs.md)

### `from`

Occurrences: 23

Context: ...THER DEALINGS IN THE # SOFTWARE.  import warnings from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("google/mobilebert-uncased")         >>> model = ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_mobilebert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...lebert import MobileBertConfig   logger = logging.get_logger(__name__)   class NoNorm(nn.Module):     def __in...

[View in documentation](modeling_mobilebert.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.cls.predictions.decode...

[View in documentation](modeling_mobilebert.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...config)         self.config = config         self.gradient_checkpointing = False          self.embeddings = MobileBertEmbe...

[View in documentation](modeling_mobilebert.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_mobilebert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 7

Context: ...en_size)         self.dropout = nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is...

[View in documentation](modeling_mobilebert.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...    input_shape = query_tensor.shape[:-1]         hidden_shape = (*input_shape, -1, self.attention_head_size)   ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `hidden_size`

Occurrences: 25

Context: ...bedding_size = config.embedding_size         self.hidden_size = config.hidden_size          self.word_embedding...

[View in documentation](modeling_mobilebert.py_docs.md)

### `hidden_states`

Occurrences: 65

Context: ...onfig.hidden_dropout_prob)      def forward(self, hidden_states: torch.Tensor, residual_tensor: torch.Tensor) -> ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_mobilebert.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_mobilebert.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_mobilebert.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=embedding_output,             attention_mask=atte...

[View in documentation](modeling_mobilebert.py_docs.md)

### `input_ids`

Occurrences: 39

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         token...

[View in documentation](modeling_mobilebert.py_docs.md)

### `input_shape`

Occurrences: 7

Context: ...or:         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_mobilebert.py_docs.md)

### `input_tensor`

Occurrences: 2

Context: ...ter(torch.ones(feat_size))      def forward(self, input_tensor: torch.Tensor) -> torch.Tensor:         return in...

[View in documentation](modeling_mobilebert.py_docs.md)

### `inputs_embeds`

Occurrences: 44

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,     ) -> tor...

[View in documentation](modeling_mobilebert.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `intermediate_output`

Occurrences: 4

Context: ...en_states: torch.Tensor) -> torch.Tensor:         intermediate_output = self.intermediate(hidden_states)         layer_...

[View in documentation](modeling_mobilebert.py_docs.md)

### `intermediate_size`

Occurrences: 3

Context: ...dense = nn.Linear(config.true_hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `intermediate_states`

Occurrences: 2

Context: ...ottleneck(config)      def forward(         self, intermediate_states: torch.Tensor, residual_tensor_1: torch.Tensor, r...

[View in documentation](modeling_mobilebert.py_docs.md)

### `intra_bottleneck_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intra_bottleneck_size)         self.LayerNorm = NORM2FN[config.normaliz...

[View in documentation](modeling_mobilebert.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...onfig.attention_probs_dropout_prob)          self.is_causal = False      def forward(         self,         q...

[View in documentation](modeling_mobilebert.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...nsor).view(*hidden_shape).transpose(1, 2)         key_layer = self.key(key_tensor).view(*hidden_shape).transp...

[View in documentation](modeling_mobilebert.py_docs.md)

### `key_query_shared_bottleneck`

Occurrences: 5

Context: ... config):         super().__init__()         self.key_query_shared_bottleneck = config.key_query_shared_bottleneck         self...

[View in documentation](modeling_mobilebert.py_docs.md)

### `key_tensor`

Occurrences: 7

Context: ...self,         query_tensor: torch.Tensor,         key_tensor: torch.Tensor,         value_tensor: torch.Tensor...

[View in documentation](modeling_mobilebert.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...rgs,             )         return BaseModelOutput(last_hidden_state=hidden_states)   class MobileBertPooler(nn.Module...

[View in documentation](modeling_mobilebert.py_docs.md)

### `layer_input`

Occurrences: 10

Context: ...nsor,         value_tensor: torch.Tensor,         layer_input: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_mobilebert.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ... -> Union[tuple, BaseModelOutput]:         for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_mobilebert.py_docs.md)

### `layer_norm`

Occurrences: 2

Context: ...ut_tensor * self.weight + self.bias   NORM2FN = {"layer_norm": nn.LayerNorm, "no_norm": NoNorm}   class Mobile...

[View in documentation](modeling_mobilebert.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...ization_type](config.true_hidden_size, eps=config.layer_norm_eps)         if not self.use_bottleneck:             ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `layer_output`

Occurrences: 12

Context: ...or_2: torch.Tensor     ) -> torch.Tensor:         layer_output = self.dense(intermediate_states)         if not ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `layer_outputs`

Occurrences: 18

Context: ...al_tensor: torch.Tensor) -> torch.Tensor:         layer_outputs = self.dense(hidden_states)         if not self.u...

[View in documentation](modeling_mobilebert.py_docs.md)

### `loss_fct`

Occurrences: 21

Context: ... and next_sentence_label is not None:             loss_fct = CrossEntropyLoss()             masked_lm_loss =...

[View in documentation](modeling_mobilebert.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...        loss_fct = CrossEntropyLoss()             masked_lm_loss = loss_fct(prediction_scores.view(-1, self.config...

[View in documentation](modeling_mobilebert.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...masking_utils import create_bidirectional_mask from ...modeling...

[View in documentation](modeling_mobilebert.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)         self.token_type_embe...

[View in documentation](modeling_mobilebert.py_docs.md)

### `modeling_bert`

Occurrences: 5

Context: ...beddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_mobilebert.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ng_utils import create_bidirectional_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_mobilebert.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_mobilebert.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_mobilebert.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_mobilebert.py_docs.md)

### `new_embeddings`

Occurrences: 6

Context: ...ions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictions.decoder = new_embe...

[View in documentation](modeling_mobilebert.py_docs.md)

### `new_num_tokens`

Occurrences: 10

Context: ...dings.bias      def resize_token_embeddings(self, new_num_tokens: Optional[int] = None) -> nn.Embedding:         #...

[View in documentation](modeling_mobilebert.py_docs.md)

### `next_sentence`

Occurrences: 2

Context: ...a restaurant, is presented unsliced."         >>> next_sentence = "The sky is blue due to the shorter wavelength ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `next_sentence_label`

Occurrences: 7

Context: ...abels: Optional[torch.LongTensor] = None,         next_sentence_label: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_mobilebert.py_docs.md)

### `next_sentence_loss`

Occurrences: 5

Context: ....config.vocab_size), labels.view(-1))             next_sentence_loss = loss_fct(seq_relationship_score.view(-1, 2), ne...

[View in documentation](modeling_mobilebert.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ions": MobileBertSelfAttention,     }      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_mobilebert.py_docs.md)

### `no_norm`

Occurrences: 1

Context: ...lf.bias   NORM2FN = {"layer_norm": nn.LayerNorm, "no_norm": NoNorm}   class MobileBertEmbeddings(nn.Module)...

[View in documentation](modeling_mobilebert.py_docs.md)

### `normalization_type`

Occurrences: 6

Context: ...en_size)          self.LayerNorm = NORM2FN[config.normalization_type](config.hidden_size)         self.dropout = nn.Dr...

[View in documentation](modeling_mobilebert.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...nit__()         self.config = config         self.num_attention_heads = config.num_attention_heads         self.attenti...

[View in documentation](modeling_mobilebert.py_docs.md)

### `num_choices`

Occurrences: 8

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modeling_mobilebert.py_docs.md)

### `num_feedforward_networks`

Occurrences: 5

Context: ...e_bottleneck = config.use_bottleneck         self.num_feedforward_networks = config.num_feedforward_networks          self.a...

[View in documentation](modeling_mobilebert.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...st([MobileBertLayer(config) for _ in range(config.num_hidden_layers)])      def forward(         self,         hidden...

[View in documentation](modeling_mobilebert.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.config = config ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...b_size, config.embedding_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_mobilebert.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ...bedding(config.vocab_size, config.embedding_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_mobilebert.py_docs.md)

### `pooled_output`

Occurrences: 22

Context: ...turn first_token_tensor         else:             pooled_output = self.dense(first_token_tensor)             pool...

[View in documentation](modeling_mobilebert.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,         )   @auto_docstring(     c...

[View in documentation](modeling_mobilebert.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_mobilebert.py_docs.md)

### `position_ids`

Occurrences: 37

Context: ...nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_mobilebert.py_docs.md)

### `post_init`

Occurrences: 8

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_mobilebert.py_docs.md)

### `prediction_logits`

Occurrences: 5

Context: ...nce prediction         (classification) loss.     prediction_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_mobilebert.py_docs.md)

### `prediction_scores`

Occurrences: 10

Context: ...ce_output: torch.Tensor) -> torch.Tensor:         prediction_scores = self.predictions(sequence_output)         retur...

[View in documentation](modeling_mobilebert.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_mobilebert.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...utils import ModelOutput, T...

[View in documentation](modeling_mobilebert.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...del(config, add_pooling_layer=False)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_mobilebert.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...ention_head_size)          # get all proj         query_layer = self.query(query_tensor).view(*hidden_shape).tr...

[View in documentation](modeling_mobilebert.py_docs.md)

### `query_tensor`

Occurrences: 8

Context: ...l = False      def forward(         self,         query_tensor: torch.Tensor,         key_tensor: torch.Tensor, ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_mobilebert.py_docs.md)

### `reshaped_logits`

Occurrences: 3

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_mobilebert.py_docs.md)

### `residual_tensor`

Occurrences: 6

Context: ...   def forward(self, hidden_states: torch.Tensor, residual_tensor: torch.Tensor) -> torch.Tensor:         layer_out...

[View in documentation](modeling_mobilebert.py_docs.md)

### `resize_token_embeddings`

Occurrences: 4

Context: ...s.predictions.bias = new_embeddings.bias      def resize_token_embeddings(self, new_num_tokens: Optional[int] = None) -> nn...

[View in documentation](modeling_mobilebert.py_docs.md)

### `return_dict`

Occurrences: 7

Context: ...         inputs_embeds=inputs_embeds,             return_dict=True,             **kwargs,         )         seq...

[View in documentation](modeling_mobilebert.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...  >>> encoding = tokenizer(prompt, next_sentence, return_tensors="pt")          >>> outputs = model(**encoding, la...

[View in documentation](modeling_mobilebert.py_docs.md)

### `self_attention_output`

Occurrences: 2

Context: ...ensor, layer_input = [hidden_states] * 4          self_attention_output, _ = self.attention(             query_tensor,   ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_mobilebert.py_docs.md)

### `seq_relationship`

Occurrences: 4

Context: ...= MobileBertLMPredictionHead(config)         self.seq_relationship = nn.Linear(config.hidden_size, 2)      def forwa...

[View in documentation](modeling_mobilebert.py_docs.md)

### `seq_relationship_logits`

Occurrences: 5

Context: ...es for each vocabulary token before SoftMax).     seq_relationship_logits (`torch.FloatTensor` of shape `(batch_size, 2)`):...

[View in documentation](modeling_mobilebert.py_docs.md)

### `seq_relationship_score`

Occurrences: 10

Context: ...cores = self.predictions(sequence_output)         seq_relationship_score = self.seq_relationship(pooled_output)         re...

[View in documentation](modeling_mobilebert.py_docs.md)

### `sequence_length`

Occurrences: 8

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `sequence_output`

Occurrences: 17

Context: ...rtLMPredictionHead(config)      def forward(self, sequence_output: torch.Tensor) -> torch.Tensor:         predictio...

[View in documentation](modeling_mobilebert.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_mobilebert.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...     return self.cls.predictions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictio...

[View in documentation](modeling_mobilebert.py_docs.md)

### `shared_attention_input`

Occurrences: 3

Context: ...lif self.key_query_shared_bottleneck:             shared_attention_input = self.attention(hidden_states)             retur...

[View in documentation](modeling_mobilebert.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_mobilebert.py_docs.md)

### `start_logits`

Occurrences: 7

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_mobilebert.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...ts_embeds: Optional[torch.Tensor] = None,         start_positions: Optional[torch.Tensor] = None,         end_posit...

[View in documentation](modeling_mobilebert.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...rtConfig     base_model_prefix = "mobilebert"     supports_gradient_checkpointing = True     _supports_flash_attn = True     _suppo...

[View in documentation](modeling_mobilebert.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...tion_embeddings, config.hidden_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_mobilebert.py_docs.md)

### `token_type_ids`

Occurrences: 33

Context: ...t_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_mobilebert.py_docs.md)

### `torch`

Occurrences: 154

Context: ...aclass from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_mobilebert.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_mobilebert.py_docs.md)

### `total_loss`

Occurrences: 6

Context: ...self.cls(sequence_output, pooled_output)          total_loss = None         if labels is not None and next_sen...

[View in documentation](modeling_mobilebert.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...ddings)         return embeddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward...

[View in documentation](modeling_mobilebert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertForMultipleChoice`

Occurrences: 1

Context: ...ntions,         )   @auto_docstring # Copied from transformers.models.bert.modeling_bert.BertForMultipleChoice with Bert->MobileBert all-casing class MobileBert...

[View in documentation](modeling_mobilebert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertForQuestionAnswering`

Occurrences: 1

Context: ...ntions,         )   @auto_docstring # Copied from transformers.models.bert.modeling_bert.BertForQuestionAnswering with Bert->MobileBert all-casing class MobileBert...

[View in documentation](modeling_mobilebert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertForSequenceClassification`

Occurrences: 1

Context: ...put) e.g. for GLUE tasks.     """ ) # Copied from transformers.models.bert.modeling_bert.BertForSequenceClassification with Bert->MobileBert all-casing class MobileBert...

[View in documentation](modeling_mobilebert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertForTokenClassification`

Occurrences: 1

Context: ...ntions,         )   @auto_docstring # Copied from transformers.models.bert.modeling_bert.BertForTokenClassification with Bert->MobileBert all-casing class MobileBert...

[View in documentation](modeling_mobilebert.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...ddings)         return embeddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_mobilebert.py_docs.md)

### `trigram_input`

Occurrences: 5

Context: ... config):         super().__init__()         self.trigram_input = config.trigram_input         self.embedding_siz...

[View in documentation](modeling_mobilebert.py_docs.md)

### `true_hidden_size`

Occurrences: 13

Context: ...ads         self.attention_head_size = int(config.true_hidden_size / config.num_attention_heads)         self.all_he...

[View in documentation](modeling_mobilebert.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          embed_dim_multiplie...

[View in documentation](modeling_mobilebert.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_mobilebert.py_docs.md)

### `use_bottleneck`

Occurrences: 12

Context: ... config):         super().__init__()         self.use_bottleneck = config.use_bottleneck         self.dense = nn.L...

[View in documentation](modeling_mobilebert.py_docs.md)

### `use_bottleneck_attention`

Occurrences: 6

Context: ...ar(             config.true_hidden_size if config.use_bottleneck_attention else config.hidden_size, self.all_head_size      ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...nsor).view(*hidden_shape).transpose(1, 2)         value_layer = self.value(value_tensor).view(*hidden_shape).tr...

[View in documentation](modeling_mobilebert.py_docs.md)

### `value_tensor`

Occurrences: 7

Context: ...Tensor,         key_tensor: torch.Tensor,         value_tensor: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_mobilebert.py_docs.md)

### `vocab_size`

Occurrences: 11

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.embedding_size, padding_idx=config.pad_to...

[View in documentation](modeling_mobilebert.py_docs.md)

### `warnings`

Occurrences: 2

Context: ... USE OR OTHER DEALINGS IN THE # SOFTWARE.  import warnings from collections.abc import Callable from datacla...

[View in documentation](modeling_mobilebert.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_mobilebert.py_docs.md)

### `word_embeddings`

Occurrences: 6

Context: ...lf.hidden_size = config.hidden_size          self.word_embeddings = nn.Embedding(config.vocab_size, config.embeddin...

[View in documentation](modeling_mobilebert.py_docs.md)

