# Keywords: modeling_qdqbert.py

**File**: `src/transformers/models/deprecated/qdqbert/modeling_qdqbert.py`
**Keywords extracted**: 268

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...EntropyLoss, MSELoss  from ....activations import ACT2FN from ....cache_utils import Cache from ....modeli...

[View in documentation](modeling_qdqbert.py_docs.md)

### `AutoTokenizer`

Occurrences: 5

Context: ...ary.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ....activations ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 2

Context: ...ntingLayer from ....modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions...

[View in documentation](modeling_qdqbert.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 4

Context: ...   BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Maske...

[View in documentation](modeling_qdqbert.py_docs.md)

### `BertAttention`

Occurrences: 1

Context: ...# Based on transformers.models.bert.modeling_bert.BertAttention with Bert -> QDQBert class QDQBertAttention(nn.Mo...

[View in documentation](modeling_qdqbert.py_docs.md)

### `BertEncoder`

Occurrences: 1

Context: ...# Based on transformers.models.bert.modeling_bert.BertEncoder with Bert -> QDQBert class QDQBertEncoder(nn.Modu...

[View in documentation](modeling_qdqbert.py_docs.md)

### `BertLayer`

Occurrences: 1

Context: ...# Based on transformers.models.bert.modeling_bert.BertLayer with Bert -> QDQBert class QDQBertLayer(GradientC...

[View in documentation](modeling_qdqbert.py_docs.md)

### `BertPreTrainedModel`

Occurrences: 1

Context: ...# Based on transformers.models.bert.modeling_bert.BertPreTrainedModel with Bert -> QDQBert class QDQBertPreTrainedModel...

[View in documentation](modeling_qdqbert.py_docs.md)

### `BertPreTrainingHeads`

Occurrences: 1

Context: ...# Based on transformers.models.bert.modeling_bert.BertPreTrainingHeads with Bert -> QDQBert class QDQBertPreTrainingHead...

[View in documentation](modeling_qdqbert.py_docs.md)

### `Cache`

Occurrences: 2

Context: ...vations import ACT2FN from ....cache_utils import Cache from ....modeling_layers import GradientCheckpoin...

[View in documentation](modeling_qdqbert.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 8

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ....activations import ACT2FN from...

[View in documentation](modeling_qdqbert.py_docs.md)

### `FloatTensor`

Occurrences: 30

Context: ...or] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past_key_values_length: int = 0,...

[View in documentation](modeling_qdqbert.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...            " `labels` instead.",                 FutureWarning,             )             labels = kwargs.pop("n...

[View in documentation](modeling_qdqbert.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...tils import Cache from ....modeling_layers import GradientCheckpointingLayer from ....modeling_outputs import (     BaseModelO...

[View in documentation](modeling_qdqbert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...utf-8 # Copyright 2021 NVIDIA Corporation and The HuggingFace Team. # Copyright (c) 2018-2021, NVIDIA CORPORATI...

[View in documentation](modeling_qdqbert.py_docs.md)

### `LayerNorm`

Occurrences: 12

Context: ...ype_vocab_size, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_qdqbert.py_docs.md)

### `LongTensor`

Occurrences: 50

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modeling_qdqbert.py_docs.md)

### `ModelOutput`

Occurrences: 1

Context: ...:             Whether or not to return a [`~utils.ModelOutput`] instead of a plain tuple. """   @add_start_docs...

[View in documentation](modeling_qdqbert.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([QDQBertLayer(config) for _ in range(config.num_h...

[View in documentation](modeling_qdqbert.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 4

Context: ...utputWithCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutput,     NextSentencePredictorOutput,     QuestionAns...

[View in documentation](modeling_qdqbert.py_docs.md)

### `NextSentencePredictorOutput`

Occurrences: 4

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     NextSentencePredictorOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_qdqbert.py_docs.md)

### `Optional`

Occurrences: 90

Context: ..."  import math import warnings from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_qdqbert.py_docs.md)

### `PreTrainedModel`

Occurrences: 5

Context: ...lassifierOutput, ) from ....modeling_utils import PreTrainedModel from ....utils import (     add_code_sample_docst...

[View in documentation](modeling_qdqbert.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_qdqbert.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """PyTorch QDQBERT model."""  import math import warnings fr...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QDQBertAttention`

Occurrences: 3

Context: ...ing_bert.BertAttention with Bert -> QDQBert class QDQBertAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QDQBertConfig`

Occurrences: 6

Context: ...es_backends, ) from .configuration_qdqbert import QDQBertConfig   logger = logging.get_logger(__name__)  # soft d...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QDQBertEmbeddings`

Occurrences: 2

Context: ...ncased" _CONFIG_FOR_DOC = "QDQBertConfig"   class QDQBertEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QDQBertEncoder`

Occurrences: 2

Context: ...eling_bert.BertEncoder with Bert -> QDQBert class QDQBertEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QDQBertForMaskedLM`

Occurrences: 3

Context: ...` head on top.""", QDQBERT_START_DOCSTRING) class QDQBertForMaskedLM(QDQBertPreTrainedModel):     _tied_weights_keys =...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QDQBertForMultipleChoice`

Occurrences: 2

Context: ...ks.     """,     QDQBERT_START_DOCSTRING, ) class QDQBertForMultipleChoice(QDQBertPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QDQBertForNextSentencePrediction`

Occurrences: 4

Context: ... on top.""",     QDQBERT_START_DOCSTRING, ) class QDQBertForNextSentencePrediction(QDQBertPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QDQBertForQuestionAnswering`

Occurrences: 2

Context: ...`).     """,     QDQBERT_START_DOCSTRING, ) class QDQBertForQuestionAnswering(QDQBertPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QDQBertForSequenceClassification`

Occurrences: 2

Context: ...ks.     """,     QDQBERT_START_DOCSTRING, ) class QDQBertForSequenceClassification(QDQBertPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QDQBertForTokenClassification`

Occurrences: 2

Context: ...ks.     """,     QDQBERT_START_DOCSTRING, ) class QDQBertForTokenClassification(QDQBertPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QDQBertIntermediate`

Occurrences: 2

Context: ... if we output them         return outputs   class QDQBertIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QDQBertLMHeadModel`

Occurrences: 5

Context: ... fine-tuning.""", QDQBERT_START_DOCSTRING ) class QDQBertLMHeadModel(QDQBertPreTrainedModel):     _tied_weights_keys =...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QDQBertLMPredictionHead`

Occurrences: 3

Context: ...t.BertLMPredictionHead with Bert -> QDQBert class QDQBertLMPredictionHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QDQBertLayer`

Occurrences: 3

Context: ...odeling_bert.BertLayer with Bert -> QDQBert class QDQBertLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QDQBertModel`

Occurrences: 10

Context: ... attention mask is (precomputed for all layers in QDQBertModel forward() function)             attention_scores ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QDQBertOnlyMLMHead`

Occurrences: 3

Context: ...g_bert.BertOnlyMLMHead with Bert -> QDQBert class QDQBertOnlyMLMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QDQBertOnlyNSPHead`

Occurrences: 2

Context: ..._output)         return prediction_scores   class QDQBertOnlyNSPHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QDQBertOutput`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class QDQBertOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QDQBertPooler`

Occurrences: 2

Context: ...ttentions=all_cross_attentions,         )   class QDQBertPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QDQBertPreTrainedModel`

Occurrences: 10

Context: ...rt.BertPreTrainedModel with Bert -> QDQBert class QDQBertPreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QDQBertPreTrainingHeads`

Occurrences: 1

Context: ...t.BertPreTrainingHeads with Bert -> QDQBert class QDQBertPreTrainingHeads(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QDQBertPredictionHeadTransform`

Occurrences: 2

Context: ...oled_output)         return pooled_output   class QDQBertPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QDQBertSelfAttention`

Occurrences: 2

Context: ...out(embeddings)         return embeddings   class QDQBertSelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QDQBertSelfOutput`

Occurrences: 2

Context: ...(past_key_values,)         return outputs   class QDQBertSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QuantLinear`

Occurrences: 14

Context: ...ttention_head_size          self.query = quant_nn.QuantLinear(config.hidden_size, self.all_head_size)         s...

[View in documentation](modeling_qdqbert.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 4

Context: ...ModelOutput,     NextSentencePredictorOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_qdqbert.py_docs.md)

### `RocStories`

Occurrences: 1

Context: ... of the pooled output and a     softmax) e.g. for RocStories/SWAG tasks.     """,     QDQBERT_START_DOCSTRING,...

[View in documentation](modeling_qdqbert.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 4

Context: ...ctorOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ....modeling_u...

[View in documentation](modeling_qdqbert.py_docs.md)

### `TensorQuantizer`

Occurrences: 9

Context: ...h_quantization.nn.modules.tensor_quantizer import TensorQuantizer     except OSError:         logger.error(        ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 4

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ....modeling_utils import PreTrainedModel...

[View in documentation](modeling_qdqbert.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_qdqbert.py_docs.md)

### `__init__`

Occurrences: 44

Context: ..., position and token_type embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `_prune_heads`

Occurrences: 1

Context: ... self.embeddings.word_embeddings = value      def _prune_heads(self, heads_to_prune: dict[int, list[int]]):     ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `add_code_sample_docstrings`

Occurrences: 7

Context: ...mport PreTrainedModel from ....utils import (     add_code_sample_docstrings,     add_start_docstrings,     add_start_docstrin...

[View in documentation](modeling_qdqbert.py_docs.md)

### `add_cross_attention`

Occurrences: 7

Context: ... self.is_decoder = config.is_decoder         self.add_cross_attention = config.add_cross_attention         if self.add_...

[View in documentation](modeling_qdqbert.py_docs.md)

### `add_local`

Occurrences: 4

Context: ...# Quantize the inputs to the residual add         add_local = self.add_local_input_quantizer(hidden_states)  ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `add_local_input_quantizer`

Occurrences: 4

Context: ...ntize the inputs to the residual add         self.add_local_input_quantizer = TensorQuantizer(quant_nn.QuantLinear.default_qu...

[View in documentation](modeling_qdqbert.py_docs.md)

### `add_pooling_layer`

Occurrences: 6

Context: ...ard pass.     """      def __init__(self, config, add_pooling_layer: bool = True):         requires_backends(self, "p...

[View in documentation](modeling_qdqbert.py_docs.md)

### `add_residual`

Occurrences: 4

Context: ....add_local_input_quantizer(hidden_states)         add_residual = self.add_residual_input_quantizer(input_tensor)...

[View in documentation](modeling_qdqbert.py_docs.md)

### `add_residual_input_quantizer`

Occurrences: 4

Context: ...uantLinear.default_quant_desc_input)         self.add_residual_input_quantizer = TensorQuantizer(quant_nn.QuantLinear.default_qu...

[View in documentation](modeling_qdqbert.py_docs.md)

### `add_start_docstrings`

Occurrences: 9

Context: ...tils import (     add_code_sample_docstrings,     add_start_docstrings,     add_start_docstrings_to_model_forward,     i...

[View in documentation](modeling_qdqbert.py_docs.md)

### `add_start_docstrings_to_model_forward`

Occurrences: 9

Context: ..._sample_docstrings,     add_start_docstrings,     add_start_docstrings_to_model_forward,     is_pytorch_quantization_available,     loggi...

[View in documentation](modeling_qdqbert.py_docs.md)

### `all_cross_attentions`

Occurrences: 5

Context: ...tions = () if output_attentions else None         all_cross_attentions = () if output_attentions and self.config.add_cro...

[View in documentation](modeling_qdqbert.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_qdqbert.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...s=False,         return_dict=True,     ):         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_qdqbert.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None         all_c...

[View in documentation](modeling_qdqbert.py_docs.md)

### `attention_head_size`

Occurrences: 5

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_qdqbert.py_docs.md)

### `attention_mask`

Occurrences: 56

Context: ...ard(         self,         hidden_states,         attention_mask=None,         encoder_hidden_states=None,        ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `attention_output`

Occurrences: 9

Context: ...             output_attentions,         )         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.Softmax(dim=-1)(attention_scores)          #...

[View in documentation](modeling_qdqbert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)         self.position_embedding_type = getattr(c...

[View in documentation](modeling_qdqbert.py_docs.md)

### `attention_scores`

Occurrences: 10

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(             self.matmul_q_input_q...

[View in documentation](modeling_qdqbert.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...   models.     """      config: QDQBertConfig     base_model_prefix = "bert"     supports_gradient_checkpointing = Tr...

[View in documentation](modeling_qdqbert.py_docs.md)

### `batch_size`

Occurrences: 32

Context: ...to_model_forward(QDQBERT_INPUTS_DOCSTRING.format("batch_size, sequence_length"))     @add_code_sample_docstrin...

[View in documentation](modeling_qdqbert.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 4

Context: ... hasattr(self, "token_type_ids"):                 buffered_token_type_ids = self.token_type_ids[:, :seq_length]            ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `buffered_token_type_ids_expanded`

Occurrences: 4

Context: ...lf.token_type_ids[:, :seq_length]                 buffered_token_type_ids_expanded = buffered_token_type_ids.expand(input_shape[0], ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...Loss  from ....activations import ACT2FN from ....cache_utils import Cache from ....modeling_layers import Grad...

[View in documentation](modeling_qdqbert.py_docs.md)

### `config_class`

Occurrences: 8

Context: ...ModelOutputWithPoolingAndCrossAttentions,         config_class=_CONFIG_FOR_DOC,     )     def forward(         s...

[View in documentation](modeling_qdqbert.py_docs.md)

### `configuration_qdqbert`

Occurrences: 1

Context: ...return_docstrings,     requires_backends, ) from .configuration_qdqbert import QDQBertConfig   logger = logging.get_logge...

[View in documentation](modeling_qdqbert.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(             self.matmul_a_input_q...

[View in documentation](modeling_qdqbert.py_docs.md)

### `cross_attention`

Occurrences: 2

Context: ...er)          if self.is_decoder:             # if cross_attention save Tuple(torch.Tensor, torch.Tensor) of all cro...

[View in documentation](modeling_qdqbert.py_docs.md)

### `cross_attention_outputs`

Occurrences: 4

Context: ...past_key_values is not None else None             cross_attention_outputs = self.crossattention(                 attention_...

[View in documentation](modeling_qdqbert.py_docs.md)

### `cross_attentions`

Occurrences: 6

Context: ..._key_values is not None:             # reuse k,v, cross_attentions             key_layer = past_key_values[0]       ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `cross_attn`

Occurrences: 1

Context: ...attention=True`"                 )              # cross_attn cached key/values tuple is at positions 3,4 of pa...

[View in documentation](modeling_qdqbert.py_docs.md)

### `cross_attn_past_key_values`

Occurrences: 2

Context: ...ositions 3,4 of past_key_values tuple             cross_attn_past_key_values = past_key_values[-2:] if past_key_values is not ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `cross_attn_present_key_value`

Occurrences: 3

Context: ...ttentions if we output attention weights          cross_attn_present_key_value = None         if self.is_decoder and encoder_hid...

[View in documentation](modeling_qdqbert.py_docs.md)

### `decoder_input_ids`

Occurrences: 5

Context: ...sed, the user can optionally input only the last `decoder_input_ids` (those that             don't have their past ke...

[View in documentation](modeling_qdqbert.py_docs.md)

### `default_quant_desc_input`

Occurrences: 8

Context: ..._quantizer = TensorQuantizer(quant_nn.QuantLinear.default_quant_desc_input)         self.matmul_k_input_quantizer = TensorQu...

[View in documentation](modeling_qdqbert.py_docs.md)

### `distance_embedding`

Occurrences: 2

Context: ...= config.max_position_embeddings             self.distance_embedding = nn.Embedding(2 * config.max_position_embeddings...

[View in documentation](modeling_qdqbert.py_docs.md)

### `documentation`

Occurrences: 2

Context: ...ts from [`PreTrainedModel`]. Check the superclass documentation for the generic methods the     library implement...

[View in documentation](modeling_qdqbert.py_docs.md)

### `dummy_token`

Occurrences: 2

Context: ...s((attention_mask.shape[0], 1))], dim=-1)         dummy_token = torch.full(             (effective_batch_size, ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `effective_batch_size`

Occurrences: 2

Context: ... ):         input_shape = input_ids.shape         effective_batch_size = input_shape[0]          #  add a dummy token   ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `embed_size_per_head`

Occurrences: 2

Context: ...ape `(batch_size, num_heads, sequence_length - 1, embed_size_per_head)`):             Contains precomputed key and valu...

[View in documentation](modeling_qdqbert.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...  encoder_extended_attention_mask = None          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_qdqbert.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `encoder_attention_mask`

Occurrences: 22

Context: ...None,         encoder_hidden_states=None,         encoder_attention_mask=None,         past_key_values=None,         outpu...

[View in documentation](modeling_qdqbert.py_docs.md)

### `encoder_batch_size`

Occurrences: 2

Context: ...nd encoder_hidden_states is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_stat...

[View in documentation](modeling_qdqbert.py_docs.md)

### `encoder_extended_attention_mask`

Occurrences: 3

Context: ...(encoder_hidden_shape, device=device)             encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_ma...

[View in documentation](modeling_qdqbert.py_docs.md)

### `encoder_hidden_shape`

Occurrences: 2

Context: ...gth, _ = encoder_hidden_states.size()             encoder_hidden_shape = (encoder_batch_size, encoder_sequence_length)  ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `encoder_hidden_states`

Occurrences: 26

Context: ...dden_states,         attention_mask=None,         encoder_hidden_states=None,         encoder_attention_mask=None,       ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `encoder_outputs`

Occurrences: 7

Context: ..._length=past_key_values_length,         )         encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...ates is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_states.size()             enc...

[View in documentation](modeling_qdqbert.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `end_positions`

Occurrences: 9

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_qdqbert.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ...ed to make it broadcastable to all heads.         extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(...

[View in documentation](modeling_qdqbert.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...tn_present_key_value          layer_output = self.feed_forward_chunk(attention_output)         outputs = (layer_output...

[View in documentation](modeling_qdqbert.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_qdqbert.py_docs.md)

### `forward`

Occurrences: 24

Context: ...=torch.long), persistent=False         )      def forward(         self,         input_ids: Optional[torch....

[View in documentation](modeling_qdqbert.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...  configuration. Check out the [`~PreTrainedModel.from_pretrained`] method to load the model weights. """  QDQBERT_...

[View in documentation](modeling_qdqbert.py_docs.md)

### `from_seq_length`

Occurrences: 1

Context: ... a self-attention mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case...

[View in documentation](modeling_qdqbert.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...     extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(attention_mask, input_shape)          # If a 2D o...

[View in documentation](modeling_qdqbert.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_qdqbert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...n_qdqbert import QDQBertConfig   logger = logging.get_logger(__name__)  # soft dependency if is_pytorch_quanti...

[View in documentation](modeling_qdqbert.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.cls.predictions.decode...

[View in documentation](modeling_qdqbert.py_docs.md)

### `get_seq_length`

Occurrences: 2

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0          ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_qdqbert.py_docs.md)

### `heads_to_prune`

Occurrences: 3

Context: ...rd_embeddings = value      def _prune_heads(self, heads_to_prune: dict[int, list[int]]):         """         Prune...

[View in documentation](modeling_qdqbert.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_qdqbert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 6

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `hidden_size`

Occurrences: 31

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.po...

[View in documentation](modeling_qdqbert.py_docs.md)

### `hidden_states`

Occurrences: 77

Context: ... 2, 1, 3)      def forward(         self,         hidden_states,         attention_mask=None,         encoder_hid...

[View in documentation](modeling_qdqbert.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_qdqbert.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_qdqbert.py_docs.md)

### `input_ids`

Occurrences: 58

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         token...

[View in documentation](modeling_qdqbert.py_docs.md)

### `input_shape`

Occurrences: 15

Context: ...or:         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_qdqbert.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...desc_input)      def forward(self, hidden_states, input_tensor):         hidden_states = self.dense(hidden_state...

[View in documentation](modeling_qdqbert.py_docs.md)

### `inputs_embeds`

Occurrences: 42

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_qdqbert.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_qdqbert.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...= quant_nn.QuantLinear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `invert_attention_mask`

Occurrences: 1

Context: ...           encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_mask)         else:            ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `is_cross_attention`

Occurrences: 3

Context: ...der's padding tokens are not attended to.         is_cross_attention = encoder_hidden_states is not None          if i...

[View in documentation](modeling_qdqbert.py_docs.md)

### `is_decoder`

Occurrences: 19

Context: ...ings - 1, self.attention_head_size)          self.is_decoder = config.is_decoder          self.matmul_q_input_...

[View in documentation](modeling_qdqbert.py_docs.md)

### `is_pytorch_quantization_available`

Occurrences: 2

Context: ...s,     add_start_docstrings_to_model_forward,     is_pytorch_quantization_available,     logging,     replace_return_docstrings,     ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `key_layer`

Occurrences: 9

Context: ...        # reuse k,v, cross_attentions             key_layer = past_key_values[0]             value_layer = pa...

[View in documentation](modeling_qdqbert.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=next_d...

[View in documentation](modeling_qdqbert.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ..._cache = () if use_cache else None         for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_qdqbert.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_qdqbert.py_docs.md)

### `layer_num`

Occurrences: 1

Context: ...unes heads of the model. heads_to_prune: dict of {layer_num: list of heads to prune in this layer} See base  ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...key_value + cross_attn_present_key_value          layer_output = self.feed_forward_chunk(attention_output)      ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `layer_outputs`

Occurrences: 5

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states,   ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `lm_loss`

Occurrences: 5

Context: ...ction_scores = self.cls(sequence_output)          lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `loss_fct`

Occurrences: 20

Context: ...  labels = labels[:, 1:].contiguous()             loss_fct = CrossEntropyLoss()             lm_loss = loss_f...

[View in documentation](modeling_qdqbert.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...ction_scores = self.cls(sequence_output)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `math`

Occurrences: 2

Context: ...the License. """PyTorch QDQBERT model."""  import math import warnings from typing import Optional, Unio...

[View in documentation](modeling_qdqbert.py_docs.md)

### `matmul_a_input_quantizer`

Occurrences: 2

Context: ...uantLinear.default_quant_desc_input)         self.matmul_a_input_quantizer = TensorQuantizer(quant_nn.QuantLinear.default_qu...

[View in documentation](modeling_qdqbert.py_docs.md)

### `matmul_k_input_quantizer`

Occurrences: 2

Context: ...uantLinear.default_quant_desc_input)         self.matmul_k_input_quantizer = TensorQuantizer(quant_nn.QuantLinear.default_qu...

[View in documentation](modeling_qdqbert.py_docs.md)

### `matmul_q_input_quantizer`

Occurrences: 2

Context: ...self.is_decoder = config.is_decoder          self.matmul_q_input_quantizer = TensorQuantizer(quant_nn.QuantLinear.default_qu...

[View in documentation](modeling_qdqbert.py_docs.md)

### `matmul_v_input_quantizer`

Occurrences: 2

Context: ...uantLinear.default_quant_desc_input)         self.matmul_v_input_quantizer = TensorQuantizer(quant_nn.QuantLinear.default_qu...

[View in documentation](modeling_qdqbert.py_docs.md)

### `max_position_embeddings`

Occurrences: 7

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)         self.token_type_embe...

[View in documentation](modeling_qdqbert.py_docs.md)

### `mixed_query_layer`

Occurrences: 2

Context: ...,         output_attentions=False,     ):         mixed_query_layer = self.query(hidden_states)          # If this is...

[View in documentation](modeling_qdqbert.py_docs.md)

### `model_kwargs`

Occurrences: 2

Context: ...on_mask: Optional[torch.Tensor] = None,         **model_kwargs,     ):         input_shape = input_ids.shape    ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `modeling_bert`

Occurrences: 7

Context: ...dden_states   # Based on transformers.models.bert.modeling_bert.BertAttention with Bert -> QDQBert class QDQBertA...

[View in documentation](modeling_qdqbert.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ACT2FN from ....cache_utils import Cache from ....modeling_layers import GradientCheckpointingLayer from ....modeli...

[View in documentation](modeling_qdqbert.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...layers import GradientCheckpointingLayer from ....modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modeling_qdqbert.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...fierOutput,     TokenClassifierOutput, ) from ....modeling_utils import PreTrainedModel from ....utils import (   ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_qdqbert.py_docs.md)

### `n_layers`

Occurrences: 2

Context: ...uple(tuple(torch.FloatTensor))` of length `config.n_layers` with each tuple having 4 tensors of shape `(batc...

[View in documentation](modeling_qdqbert.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_qdqbert.py_docs.md)

### `new_embeddings`

Occurrences: 6

Context: ...ions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictions.decoder = new_embe...

[View in documentation](modeling_qdqbert.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...k is None:             attention_mask = input_ids.new_ones(input_shape)          # cut decoder_input_ids if ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `new_x_shape`

Occurrences: 2

Context: ...)      def transpose_for_scores(self, x):         new_x_shape = x.size()[:-1] + (self.num_attention_heads, self...

[View in documentation](modeling_qdqbert.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ..._mask = torch.cat([attention_mask, attention_mask.new_zeros((attention_mask.shape[0], 1))], dim=-1)         d...

[View in documentation](modeling_qdqbert.py_docs.md)

### `next_decoder_cache`

Occurrences: 4

Context: ...elf.config.add_cross_attention else None          next_decoder_cache = () if use_cache else None         for i, layer_...

[View in documentation](modeling_qdqbert.py_docs.md)

### `next_sentence`

Occurrences: 2

Context: ...a restaurant, is presented unsliced."         >>> next_sentence = "The sky is blue due to the shorter wavelength ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `next_sentence_label`

Occurrences: 3

Context: ...t sentence was random         ```"""          if "next_sentence_label" in kwargs:             warnings.warn(           ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `next_sentence_loss`

Occurrences: 5

Context: ...ionship_scores = self.cls(pooled_output)          next_sentence_loss = None         if labels is not None:            ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `num_attention_heads`

Occurrences: 7

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `num_choices`

Occurrences: 5

Context: ...ward(QDQBERT_INPUTS_DOCSTRING.format("batch_size, num_choices, sequence_length"))     @add_code_sample_docstrin...

[View in documentation](modeling_qdqbert.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...ach tuple having 4 tensors of shape `(batch_size, num_heads, sequence_length - 1, embed_size_per_head)`):    ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...eList([QDQBertLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.config = config ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `output_attentions`

Occurrences: 42

Context: ..._mask=None,         past_key_values=None,         output_attentions=False,     ):         mixed_query_layer = self.qu...

[View in documentation](modeling_qdqbert.py_docs.md)

### `output_hidden_states`

Occurrences: 33

Context: ...he=None,         output_attentions=False,         output_hidden_states=False,         return_dict=True,     ):         a...

[View in documentation](modeling_qdqbert.py_docs.md)

### `output_type`

Occurrences: 8

Context: ...(         checkpoint=_CHECKPOINT_FOR_DOC,         output_type=BaseModelOutputWithPoolingAndCrossAttentions,    ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_qdqbert.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_qdqbert.py_docs.md)

### `past_key_values`

Occurrences: 49

Context: ...one,         encoder_attention_mask=None,         past_key_values=None,         output_attentions=False,     ):    ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `past_key_values_length`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         past_key_values_length: int = 0,     ) -> torch.Tensor:         if input...

[View in documentation](modeling_qdqbert.py_docs.md)

### `past_length`

Occurrences: 3

Context: ...      if past_key_values is not None:             past_length = past_key_values.get_seq_length()              #...

[View in documentation](modeling_qdqbert.py_docs.md)

### `pooled_output`

Occurrences: 21

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_qdqbert.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             past_key_values=encode...

[View in documentation](modeling_qdqbert.py_docs.md)

### `position_embedding_type`

Occurrences: 11

Context: ... memory and exported when serialized         self.position_embedding_type = getattr(config, "position_embedding_type", "abs...

[View in documentation](modeling_qdqbert.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_qdqbert.py_docs.md)

### `position_ids`

Occurrences: 38

Context: ... nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_qdqbert.py_docs.md)

### `position_ids_l`

Occurrences: 2

Context: ... seq_length = hidden_states.size()[1]             position_ids_l = torch.arange(seq_length, dtype=torch.long, devi...

[View in documentation](modeling_qdqbert.py_docs.md)

### `position_ids_r`

Occurrences: 2

Context: ...ice=hidden_states.device).view(-1, 1)             position_ids_r = torch.arange(seq_length, dtype=torch.long, devi...

[View in documentation](modeling_qdqbert.py_docs.md)

### `positional_embedding`

Occurrences: 6

Context: ...nce = position_ids_l - position_ids_r             positional_embedding = self.distance_embedding(distance + self.max_pos...

[View in documentation](modeling_qdqbert.py_docs.md)

### `post_init`

Occurrences: 8

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_qdqbert.py_docs.md)

### `prediction_logits`

Occurrences: 1

Context: ...       >>> outputs = model(**inputs)          >>> prediction_logits = outputs.logits         ```"""         return_di...

[View in documentation](modeling_qdqbert.py_docs.md)

### `prediction_scores`

Occurrences: 12

Context: ...      def forward(self, sequence_output):         prediction_scores = self.predictions(sequence_output)         retur...

[View in documentation](modeling_qdqbert.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...ions=outputs.cross_attentions,         )      def prepare_inputs_for_generation(         self,         input_ids: Optional[torch....

[View in documentation](modeling_qdqbert.py_docs.md)

### `present_key_value`

Occurrences: 5

Context: ...utputs = self_attention_outputs[1:-1]             present_key_value = self_attention_outputs[-1]         else:       ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_qdqbert.py_docs.md)

### `prune_heads`

Occurrences: 1

Context: ...:             self.encoder.layer[layer].attention.prune_heads(heads)      @add_start_docstrings_to_model_forwar...

[View in documentation](modeling_qdqbert.py_docs.md)

### `pytorch_quantization`

Occurrences: 4

Context: ...h_quantization_available():     try:         from pytorch_quantization import nn as quant_nn         from pytorch_quanti...

[View in documentation](modeling_qdqbert.py_docs.md)

### `pytorch_quantization.nn.modules.tensor_quantizer`

Occurrences: 1

Context: ...h_quantization import nn as quant_nn         from pytorch_quantization.nn.modules.tensor_quantizer import TensorQuantizer     except OSError:       ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...del(config, add_pooling_layer=False)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_qdqbert.py_docs.md)

### `quant_nn`

Occurrences: 15

Context: ...y:         from pytorch_quantization import nn as quant_nn         from pytorch_quantization.nn.modules.tens...

[View in documentation](modeling_qdqbert.py_docs.md)

### `query_layer`

Occurrences: 5

Context: ...se_for_scores(self.value(hidden_states))          query_layer = self.transpose_for_scores(mixed_query_layer)   ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ...osition_embedding_type", "absolute")         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_qdqbert.py_docs.md)

### `relative_key`

Occurrences: 3

Context: ...ute")         if self.position_embedding_type == "relative_key" or self.position_embedding_type == "relative_key...

[View in documentation](modeling_qdqbert.py_docs.md)

### `relative_key_query`

Occurrences: 3

Context: ...relative_key" or self.position_embedding_type == "relative_key_query":             self.max_position_embeddings = conf...

[View in documentation](modeling_qdqbert.py_docs.md)

### `relative_position_scores`

Occurrences: 2

Context: ...embedding_type == "relative_key":                 relative_position_scores = torch.einsum("bhld,lrd->bhlr", query_layer, pos...

[View in documentation](modeling_qdqbert.py_docs.md)

### `relative_position_scores_key`

Occurrences: 2

Context: ...uery_layer, positional_embedding)                 relative_position_scores_key = torch.einsum("bhrd,lrd->bhlr", key_layer, posit...

[View in documentation](modeling_qdqbert.py_docs.md)

### `relative_position_scores_query`

Occurrences: 2

Context: ...ing_type == "relative_key_query":                 relative_position_scores_query = torch.einsum("bhld,lrd->bhlr", query_layer, pos...

[View in documentation](modeling_qdqbert.py_docs.md)

### `remove_prefix_length`

Occurrences: 3

Context: ...input_ids.shape[1] > past_length:                 remove_prefix_length = past_length             else:                 #...

[View in documentation](modeling_qdqbert.py_docs.md)

### `replace_return_docstrings`

Occurrences: 3

Context: ..._pytorch_quantization_available,     logging,     replace_return_docstrings,     requires_backends, ) from .configuration_qdq...

[View in documentation](modeling_qdqbert.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...,     logging,     replace_return_docstrings,     requires_backends, ) from .configuration_qdqbert import QDQBertConf...

[View in documentation](modeling_qdqbert.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_qdqbert.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...ables so that the bias is correctly resized with `resize_token_embeddings`      def forward(self, hidden_states):         h...

[View in documentation](modeling_qdqbert.py_docs.md)

### `return_dict`

Occurrences: 59

Context: ...alse,         output_hidden_states=False,         return_dict=True,     ):         all_hidden_states = () if ou...

[View in documentation](modeling_qdqbert.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...  >>> inputs = tokenizer("Hello, my dog is cute", return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `self_attention_outputs`

Occurrences: 5

Context: ... if past_key_values is not None else None         self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `self_attn_past_key_values`

Occurrences: 2

Context: ...ched key/values tuple is at positions 1,2         self_attn_past_key_values = past_key_values[:2] if past_key_values is not N...

[View in documentation](modeling_qdqbert.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...,         output_attentions=False,     ):         self_outputs = self.self(             hidden_states,          ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `seq_len_dim`

Occurrences: 1

Context: ... config):         super().__init__()         self.seq_len_dim = 1         self.attention = QDQBertAttention(con...

[View in documentation](modeling_qdqbert.py_docs.md)

### `seq_length`

Occurrences: 14

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_qdqbert.py_docs.md)

### `seq_relationship`

Occurrences: 4

Context: ... config):         super().__init__()         self.seq_relationship = nn.Linear(config.hidden_size, 2)      def forwa...

[View in documentation](modeling_qdqbert.py_docs.md)

### `seq_relationship_score`

Occurrences: 4

Context: ...2)      def forward(self, pooled_output):         seq_relationship_score = self.seq_relationship(pooled_output)         re...

[View in documentation](modeling_qdqbert.py_docs.md)

### `seq_relationship_scores`

Occurrences: 4

Context: ...   )          pooled_output = outputs[1]          seq_relationship_scores = self.cls(pooled_output)          next_sentence_...

[View in documentation](modeling_qdqbert.py_docs.md)

### `sequence_length`

Occurrences: 21

Context: ...ward(QDQBERT_INPUTS_DOCSTRING.format("batch_size, sequence_length"))     @add_code_sample_docstrings(         check...

[View in documentation](modeling_qdqbert.py_docs.md)

### `sequence_output`

Occurrences: 18

Context: ...rtLMPredictionHead(config)      def forward(self, sequence_output):         prediction_scores = self.predictions(se...

[View in documentation](modeling_qdqbert.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_qdqbert.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...     return self.cls.predictions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictio...

[View in documentation](modeling_qdqbert.py_docs.md)

### `shifted_prediction_scores`

Occurrences: 2

Context: ...rediction scores and input ids by one             shifted_prediction_scores = prediction_scores[:, :-1, :].contiguous()      ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_qdqbert.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_qdqbert.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `start_positions`

Occurrences: 9

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_qdqbert.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ... QDQBertConfig     base_model_prefix = "bert"     supports_gradient_checkpointing = True   QDQBERT_START_DOCSTRING = r"""      This...

[View in documentation](modeling_qdqbert.py_docs.md)

### `tensor_quantizer`

Occurrences: 1

Context: ...t_nn         from pytorch_quantization.nn.modules.tensor_quantizer import TensorQuantizer     except OSError:       ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `to_seq_length`

Occurrences: 1

Context: ... mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case we just need t...

[View in documentation](modeling_qdqbert.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...tion_embeddings, config.hidden_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_qdqbert.py_docs.md)

### `token_type_ids`

Occurrences: 44

Context: ...     )         self.register_buffer(             "token_type_ids", torch.zeros(self.position_ids.size(), dtype=tor...

[View in documentation](modeling_qdqbert.py_docs.md)

### `torch`

Occurrences: 127

Context: ...rnings from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_qdqbert.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_qdqbert.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_qdqbert.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...sidual)         return hidden_states   # Based on transformers.models.bert.modeling_bert.BertAttention with Bert...

[View in documentation](modeling_qdqbert.py_docs.md)

### `transpose_for_scores`

Occurrences: 8

Context: ...nn.QuantLinear.default_quant_desc_input)      def transpose_for_scores(self, x):         new_x_shape = x.size()[:-1] + (...

[View in documentation](modeling_qdqbert.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_qdqbert.py_docs.md)

### `typing`

Occurrences: 1

Context: ...QBERT model."""  import math import warnings from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_qdqbert.py_docs.md)

### `use_cache`

Occurrences: 17

Context: ..._mask=None,         past_key_values=None,         use_cache=None,         output_attentions=False,         ou...

[View in documentation](modeling_qdqbert.py_docs.md)

### `use_return_dict`

Occurrences: 8

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if self.config.is_decoder:             u...

[View in documentation](modeling_qdqbert.py_docs.md)

### `value_layer`

Occurrences: 8

Context: ...       key_layer = past_key_values[0]             value_layer = past_key_values[1]             attention_mask =...

[View in documentation](modeling_qdqbert.py_docs.md)

### `value_states`

Occurrences: 5

Context: ....Tensor, torch.Tensor) of all cross attention key/value_states.             # Further calls to cross_attention l...

[View in documentation](modeling_qdqbert.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_qdqbert.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_qdqbert.py_docs.md)

### `warnings`

Occurrences: 2

Context: ... """PyTorch QDQBERT model."""  import math import warnings from typing import Optional, Union  import torch ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `with`

Occurrences: 29

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_qdqbert.py_docs.md)

### `word`

Occurrences: 2

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_qdqbert.py_docs.md)

### `word_embeddings`

Occurrences: 4

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_qdqbert.py_docs.md)

