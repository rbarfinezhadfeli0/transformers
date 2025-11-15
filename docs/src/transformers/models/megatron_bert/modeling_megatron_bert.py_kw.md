# Keywords: modeling_megatron_bert.py

**File**: `src/transformers/models/megatron_bert/modeling_megatron_bert.py`
**Keywords extracted**: 258

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ...tr(self, "crossattention"):                 raise AttributeError(                     f"If `encoder_hidden_states`...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `AutoTokenizer`

Occurrences: 7

Context: ...   ```python         >>> from transformers import AutoTokenizer, MegatronBertForPreTraining         >>> import to...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 3

Context: ...   BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Maske...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `BertAttention`

Occurrences: 1

Context: ...   # Based transformers.models.bert.modeling_bert.BertAttention. Added LayerNorm. class MegatronBertAttention(nn....

[View in documentation](modeling_megatron_bert.py_docs.md)

### `BertForPreTrainingOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertForPreTrainingOutput with Bert->MegatronBert class MegatronBertForPreT...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->MegatronBert class MegatronBertInterme...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `BertLayer`

Occurrences: 1

Context: ...# Based on transformers.models.bert.modeling_bert.BertLayer. Added LayerNorm. class MegatronBertLayer(Gradien...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...# Based on transformers.models.bert.modeling_bert.BertOutput. Moved LayerNorm to MegatronBertLayer below. clas...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `BertPooler`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPooler with Bert->MegatronBert class MegatronBertPooler(...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `BertPreTrainingHeads`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPreTrainingHeads with Bert->MegatronBert class MegatronBertPreTrai...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `BertPredictionHeadTransform`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPredictionHeadTransform with Bert->MegatronBert class MegatronBertPredict...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `BertSelfAttention`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfAttention with Bert->MegatronBert class MegatronBertSelfAtt...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...   # Based transformers.models.bert.modeling_bert.BertSelfOutput. Moved LayerNorm to MegatronBertAttention below. ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `Cache`

Occurrences: 7

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 8

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_megatron_bert.py_docs.md)

### `FloatTensor`

Occurrences: 43

Context: ...ch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         encoder_hidden_states: Optional[...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...            " `labels` instead.",                 FutureWarning,             )             labels = kwargs.pop("n...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...rt GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... 2018 The Google AI Language Team Authors and The HuggingFace Inc. team. # Copyright (c) 2018-2021, NVIDIA CORP...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `LayerNorm`

Occurrences: 13

Context: ... is applied after the 1st dropout.         # self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `LongTensor`

Occurrences: 53

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBert`

Occurrences: 13

Context: ...s.bert.modeling_bert.BertSelfAttention with Bert->MegatronBert class MegatronBertSelfAttention(nn.Module):     d...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertAttention`

Occurrences: 4

Context: ....modeling_bert.BertSelfOutput. Moved LayerNorm to MegatronBertAttention below. class MegatronBertSelfOutput(nn.Module):  ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertConfig`

Occurrences: 3

Context: ... logging from .configuration_megatron_bert import MegatronBertConfig   logger = logging.get_logger(__name__)   class M...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertEmbeddings`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class MegatronBertEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertEncoder`

Occurrences: 2

Context: ...ntion_output)         return layer_output   class MegatronBertEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertForCausalLM`

Occurrences: 5

Context: ... head on top for CLM fine-tuning.     """ ) class MegatronBertForCausalLM(MegatronBertPreTrainedModel, GenerationMixin):   ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertForMaskedLM`

Occurrences: 3

Context: ...oss_attentions,         )   @auto_docstring class MegatronBertForMaskedLM(MegatronBertPreTrainedModel):     _tied_weights_k...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertForMultipleChoice`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class MegatronBertForMultipleChoice(MegatronBertPreTrainedModel):     def __init__(se...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertForNextSentencePrediction`

Occurrences: 4

Context: ...on (classification)` head on top.     """ ) class MegatronBertForNextSentencePrediction(MegatronBertPreTrainedModel):     def __init__(se...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertForPreTraining`

Occurrences: 5

Context: ...string(     custom_intro="""     Output type of [`MegatronBertForPreTraining`].     """ ) # Copied from transformers.models.be...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertForPreTrainingOutput`

Occurrences: 3

Context: ...orPreTrainingOutput with Bert->MegatronBert class MegatronBertForPreTrainingOutput(ModelOutput):     r"""     loss (*optional*, retu...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class MegatronBertForQuestionAnswering(MegatronBertPreTrainedModel):     def __init__(se...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertForSequenceClassification`

Occurrences: 2

Context: ...oled output) e.g. for GLUE tasks.     """ ) class MegatronBertForSequenceClassification(MegatronBertPreTrainedModel):     def __init__(se...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class MegatronBertForTokenClassification(MegatronBertPreTrainedModel):     def __init__(se...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertIntermediate`

Occurrences: 2

Context: ...rt.BertIntermediate with Bert->MegatronBert class MegatronBertIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertLMPredictionHead`

Occurrences: 4

Context: ...ertLMPredictionHead with Bert->MegatronBert class MegatronBertLMPredictionHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertLayer`

Occurrences: 3

Context: ...bert.modeling_bert.BertOutput. Moved LayerNorm to MegatronBertLayer below. class MegatronBertOutput(nn.Module):     d...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertModel`

Occurrences: 11

Context: ... attention mask is (precomputed for all layers in MegatronBertModel forward() function)             attention_scores ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertOnlyMLMHead`

Occurrences: 3

Context: ...ert.BertOnlyMLMHead with Bert->MegatronBert class MegatronBertOnlyMLMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertOnlyNSPHead`

Occurrences: 2

Context: ...ert.BertOnlyNSPHead with Bert->MegatronBert class MegatronBertOnlyNSPHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertOutput`

Occurrences: 2

Context: ...Moved LayerNorm to MegatronBertLayer below. class MegatronBertOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertPooler`

Occurrences: 2

Context: ...ing_bert.BertPooler with Bert->MegatronBert class MegatronBertPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertPreTrainedModel`

Occurrences: 11

Context: ...s, seq_relationship_score   @auto_docstring class MegatronBertPreTrainedModel(PreTrainedModel):     config: MegatronBertConfig ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertPreTrainingHeads`

Occurrences: 2

Context: ...ertPreTrainingHeads with Bert->MegatronBert class MegatronBertPreTrainingHeads(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertPredictionHeadTransform`

Occurrences: 2

Context: ...ictionHeadTransform with Bert->MegatronBert class MegatronBertPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertSelfAttention`

Occurrences: 2

Context: ...t.BertSelfAttention with Bert->MegatronBert class MegatronBertSelfAttention(nn.Module):     def __init__(self, config, layer_...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MegatronBertSelfOutput`

Occurrences: 2

Context: ...d LayerNorm to MegatronBertAttention below. class MegatronBertSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...rt apply_chunking_to_forward from ...utils import ModelOutput, auto_docstring, logging from .configuration_mega...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([MegatronBertLayer(config, layer_idx=i) for i in ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...utputWithCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutput,     NextSentencePredictorOutput,     QuestionAns...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `NextSentencePredictorOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     NextSentencePredictorOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `Optional`

Occurrences: 129

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch MegatronBERT model."""  import math import warnin...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...ModelOutput,     NextSentencePredictorOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...ctorOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `SoftMax`

Occurrences: 2

Context: ...ing head (scores for each vocabulary token before SoftMax).     seq_relationship_logits (`torch.FloatTensor...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...    if not self.is_decoder:                 raise TypeError(f"{self} should be used as a decoder model if cro...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `__init__`

Occurrences: 46

Context: ..., position and token_type embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `add_binary_head`

Occurrences: 2

Context: ...ions.bias",     }      def __init__(self, config, add_binary_head=True):         r"""         add_binary_head (`boo...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `add_cross_attention`

Occurrences: 7

Context: ... self.is_decoder = config.is_decoder         self.add_cross_attention = config.add_cross_attention         if self.add_...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `add_pooling_layer`

Occurrences: 7

Context: ...ard pass.     """      def __init__(self, config, add_pooling_layer=True):         r"""         add_pooling_layer (bo...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `all_cross_attentions`

Occurrences: 5

Context: ...tions = () if output_attentions else None         all_cross_attentions = () if output_attentions and self.config.add_cro...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...nfig), DynamicCache(config=self.config))          all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None         all_c...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `attention_head_size`

Occurrences: 6

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `attention_mask`

Occurrences: 53

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `attention_output`

Occurrences: 9

Context: ... cache_position=cache_position,         )         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)          self.is_decoder = config.is_decoder    ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `attention_scores`

Occurrences: 6

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `auto_docstring`

Occurrences: 21

Context: ...king_to_forward from ...utils import ModelOutput, auto_docstring, logging from .configuration_megatron_bert import...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...TrainedModel):     config: MegatronBertConfig     base_model_prefix = "bert"     supports_gradient_checkpointing = Tr...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `batch_size`

Occurrences: 22

Context: ...or] = None,     ) -> tuple[torch.Tensor]:         batch_size, seq_length, _ = hidden_states.shape         quer...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `cache`

Occurrences: 2

Context: ... can subsequently re-use all key/value_layer from cache                     curr_past_key_values = past_k...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `cache_position`

Occurrences: 21

Context: ...utput_attentions: Optional[bool] = False,         cache_position: Optional[torch.Tensor] = None,     ) -> tuple[to...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ...dx=None):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `configuration_megatron_bert`

Occurrences: 1

Context: ...import ModelOutput, auto_docstring, logging from .configuration_megatron_bert import MegatronBertConfig   logger = logging.get_...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `context_layer`

Occurrences: 7

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `cross_attention_outputs`

Occurrences: 3

Context: ...s_attention=True`"                 )              cross_attention_outputs = self.crossattention(                 attention_...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `cross_attentions`

Occurrences: 6

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_layer = curr_past_key_values.laye...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...ll key/value_layer from cache                     curr_past_key_values = past_key_values.cross_attention_cache          ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...  curr_past_key_values = past_key_values          current_states = encoder_hidden_states if is_cross_attention els...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `custom_intro`

Occurrences: 5

Context: ...s_(module.bias)   @dataclass @auto_docstring(     custom_intro="""     Output type of [`MegatronBertForPreTraini...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...port math import warnings from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...nBERT model."""  import math import warnings from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `dummy_token`

Occurrences: 2

Context: ...s((attention_mask.shape[0], 1))], dim=-1)         dummy_token = torch.full(             (effective_batch_size, ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `effective_batch_size`

Occurrences: 2

Context: ...s):         input_shape = input_ids.shape         effective_batch_size = input_shape[0]          #  add a dummy token   ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...  encoder_extended_attention_mask = None          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `encoder_attention_mask`

Occurrences: 15

Context: ...ates: Optional[torch.FloatTensor] = None,         encoder_attention_mask: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `encoder_batch_size`

Occurrences: 2

Context: ...nd encoder_hidden_states is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_stat...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `encoder_extended_attention_mask`

Occurrences: 3

Context: ...(encoder_hidden_shape, device=device)             encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_ma...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `encoder_hidden_shape`

Occurrences: 2

Context: ...gth, _ = encoder_hidden_states.size()             encoder_hidden_shape = (encoder_batch_size, encoder_sequence_length)  ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `encoder_hidden_states`

Occurrences: 25

Context: ...mask: Optional[torch.FloatTensor] = None,         encoder_hidden_states: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `encoder_outputs`

Occurrences: 7

Context: ..._length=past_key_values_length,         )         encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `encoder_sequence_length`

Occurrences: 2

Context: ...ates is not None:             encoder_batch_size, encoder_sequence_length, _ = encoder_hidden_states.size()             enc...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ...ed to make it broadcastable to all heads.         extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `forward`

Occurrences: 25

Context: ...and((1, -1)), persistent=False         )      def forward(         self,         input_ids: Optional[torch....

[View in documentation](modeling_megatron_bert.py_docs.md)

### `from`

Occurrences: 29

Context: ...gatronBERT model."""  import math import warnings from dataclasses import dataclass from typing import O...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("nvidia/megatron-bert-cased-345m")         >>> mo...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `from_seq_length`

Occurrences: 1

Context: ... a self-attention mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...     extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(attention_mask, input_shape)          # If a 2D o...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...bert import MegatronBertConfig   logger = logging.get_logger(__name__)   class MegatronBertEmbeddings(nn.Modul...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `get_output_embeddings`

Occurrences: 3

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.cls.predictions.decode...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...0 if past_key_values is None else past_key_values.get_seq_length()          if attention_mask is None:            ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...den_size, eps=config.layer_norm_eps)         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 6

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `hidden_size`

Occurrences: 30

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.po...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `hidden_states`

Occurrences: 74

Context: ...layer_idx      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_megatron_bert.py_docs.md)

### `input_ids`

Occurrences: 53

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         token...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `input_shape`

Occurrences: 11

Context: ...or:         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `input_tensor`

Occurrences: 2

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `inputs_embeds`

Occurrences: 45

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...    ln_output = self.ln(attention_output)         intermediate_output = self.intermediate(ln_output)         layer_outp...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `invert_attention_mask`

Occurrences: 1

Context: ...           encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_mask)         else:            ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ..., 2         )          is_updated = False         is_cross_attention = encoder_hidden_states is not None         if pa...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `is_decoder`

Occurrences: 15

Context: ...onfig.attention_probs_dropout_prob)          self.is_decoder = config.is_decoder         self.layer_idx = laye...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `is_updated`

Occurrences: 5

Context: ...e).transpose(             1, 2         )          is_updated = False         is_cross_attention = encoder_hidd...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `key_layer`

Occurrences: 7

Context: ...        # reuse k,v, cross_attentions             key_layer = curr_past_key_values.layers[self.layer_idx].key...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `layer_idx`

Occurrences: 17

Context: ...ention(nn.Module):     def __init__(self, config, layer_idx=None):         super().__init__()         if conf...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...fig.add_cross_attention else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...ttentions if we output attention weights          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states,   ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `ln_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         ln_output = self.ln(attention_output)         intermediate_...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `ln_outputs`

Occurrences: 2

Context: ...or] = None,     ) -> tuple[torch.Tensor]:         ln_outputs = self.ln(hidden_states)         self_outputs = s...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `loss_fct`

Occurrences: 21

Context: ... and next_sentence_label is not None:             loss_fct = CrossEntropyLoss()             masked_lm_loss =...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `masked_lm_loss`

Occurrences: 7

Context: ...        loss_fct = CrossEntropyLoss()             masked_lm_loss = loss_fct(prediction_scores.view(-1, self.config...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `math`

Occurrences: 2

Context: ...icense. """PyTorch MegatronBERT model."""  import math import warnings from dataclasses import dataclass...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)         self.token_type_embe...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `model_kwargs`

Occurrences: 1

Context: ...eneration(self, input_ids, attention_mask=None, **model_kwargs):         input_shape = input_ids.shape         e...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `modeling_bert`

Occurrences: 13

Context: ...beddings   # copied from transformers.models.bert.modeling_bert.BertSelfAttention with Bert->MegatronBert class M...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `new_embeddings`

Occurrences: 9

Context: ...ions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictions.decoder = new_embe...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ..._mask = torch.cat([attention_mask, attention_mask.new_zeros((attention_mask.shape[0], 1))], dim=-1)         d...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `next_sentence`

Occurrences: 2

Context: ...a restaurant, is presented unsliced."         >>> next_sentence = "The sky is blue due to the shorter wavelength ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `next_sentence_label`

Occurrences: 7

Context: ...abels: Optional[torch.LongTensor] = None,         next_sentence_label: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `next_sentence_loss`

Occurrences: 7

Context: ....config.vocab_size), labels.view(-1))             next_sentence_loss = loss_fct(seq_relationship_score.view(-1, 2), ne...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `num_attention_heads`

Occurrences: 9

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `num_choices`

Occurrences: 8

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...  # we need to make broadcastable to [batch_size, num_heads, seq_length, seq_length]         if self.config.i...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...tLayer(config, layer_idx=i) for i in range(config.num_hidden_layers)])          # The final layer norm. We removed th...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels          self.bert = Megatron...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `output_attentions`

Occurrences: 45

Context: ... past_key_values: Optional[Cache] = None,         output_attentions: Optional[bool] = False,         cache_position: ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `output_hidden_states`

Occurrences: 35

Context: ...utput_attentions: Optional[bool] = False,         output_hidden_states: Optional[bool] = False,         return_dict: Opt...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `past_key_values`

Occurrences: 38

Context: ...ates: Optional[torch.FloatTensor] = None,         past_key_values: Optional[Cache] = None,         output_attention...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `past_key_values_length`

Occurrences: 7

Context: ...mbeds: Optional[torch.LongTensor] = None,         past_key_values_length: int = 0,     ) -> torch.Tensor:         if input...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `pooled_output`

Occurrences: 23

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             past_key_values=encode...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `position_ids`

Occurrences: 40

Context: ...nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `post_init`

Occurrences: 9

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `prediction_logits`

Occurrences: 6

Context: ...nce prediction         (classification) loss.     prediction_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `prediction_scores`

Occurrences: 12

Context: ...ce_output: torch.Tensor) -> torch.Tensor:         prediction_scores = self.predictions(sequence_output)         retur...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(self, input_ids, attention_mask=None, **model_kwa...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...del(config, add_pooling_layer=False)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `query_layer`

Occurrences: 4

Context: ...size, seq_length, _ = hidden_states.shape         query_layer = self.query(hidden_states)         query_layer =...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_megatron_bert.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `return_dict`

Occurrences: 65

Context: ...ut_hidden_states: Optional[bool] = False,         return_dict: Optional[bool] = True,         cache_position: O...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...  >>> inputs = tokenizer("Hello, my dog is cute", return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...           curr_past_key_values = past_key_values.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...ched key/values tuple is at positions 1,2         self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...      ln_outputs = self.ln(hidden_states)         self_outputs = self.self(             ln_outputs,             ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = MegatronBertAttentio...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `seq_relationship`

Occurrences: 4

Context: ... config):         super().__init__()         self.seq_relationship = nn.Linear(config.hidden_size, 2)      def forwa...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `seq_relationship_logits`

Occurrences: 5

Context: ...es for each vocabulary token before SoftMax).     seq_relationship_logits (`torch.FloatTensor` of shape `(batch_size, 2)`):...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `seq_relationship_score`

Occurrences: 8

Context: ...2)      def forward(self, pooled_output):         seq_relationship_score = self.seq_relationship(pooled_output)         re...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `seq_relationship_scores`

Occurrences: 4

Context: ...   )          pooled_output = outputs[1]          seq_relationship_scores = self.cls(pooled_output)          next_sentence_...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `sequence_length`

Occurrences: 9

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `sequence_output`

Occurrences: 18

Context: ...rtLMPredictionHead(config)      def forward(self, sequence_output: torch.Tensor) -> torch.Tensor:         predictio...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `set_output_embeddings`

Occurrences: 3

Context: ...     return self.cls.predictions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictio...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...tronBertConfig     base_model_prefix = "bert"     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `to_seq_length`

Occurrences: 1

Context: ... mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case we just need t...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...tion_embeddings, config.hidden_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `token_type_ids`

Occurrences: 38

Context: ...t_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `torch`

Occurrences: 149

Context: ...aclass from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `total_loss`

Occurrences: 10

Context: ...self.cls(sequence_output, pooled_output)          total_loss = None         if labels is not None and next_sen...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `transformers`

Occurrences: 16

Context: ...ddings)         return embeddings   # copied from transformers.models.bert.modeling_bert.BertSelfAttention with ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertForPreTrainingOutput`

Occurrences: 1

Context: ...tronBertForPreTraining`].     """ ) # Copied from transformers.models.bert.modeling_bert.BertForPreTrainingOutput with Bert->MegatronBert class MegatronBertForPreT...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->MegatronBert class MegatronBertInterme...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertLMPredictionHead`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertLMPredictionHead with Bert->MegatronBert class MegatronBertLMPredi...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOnlyMLMHead`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOnlyMLMHead with Bert->MegatronBert class MegatronBertOnlyMLM...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOnlyNSPHead`

Occurrences: 1

Context: ...         return prediction_scores   # Copied from transformers.models.bert.modeling_bert.BertOnlyNSPHead with Bert->MegatronBert class MegatronBertOnlyNSP...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPooler`

Occurrences: 1

Context: ...s=all_cross_attentions,         )   # Copied from transformers.models.bert.modeling_bert.BertPooler with Bert->MegatronBert class MegatronBertPooler(...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPreTrainingHeads`

Occurrences: 1

Context: ...    return seq_relationship_score   # Copied from transformers.models.bert.modeling_bert.BertPreTrainingHeads with Bert->MegatronBert class MegatronBertPreTrai...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPredictionHeadTransform`

Occurrences: 1

Context: ...put)         return pooled_output   # Copied from transformers.models.bert.modeling_bert.BertPredictionHeadTransform with Bert->MegatronBert class MegatronBertPredict...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfAttention`

Occurrences: 1

Context: ...ddings)         return embeddings   # copied from transformers.models.bert.modeling_bert.BertSelfAttention with Bert->MegatronBert class MegatronBertSelfAtt...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          # In Megatron, laye...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t warnings from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `use_cache`

Occurrences: 18

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = None,         output_attentions...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `use_return_dict`

Occurrences: 9

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if self.config.is_decoder:             u...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `value_layer`

Occurrences: 9

Context: ... generated id, we can subsequently re-use all key/value_layer from cache                     curr_past_key_valu...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `vocab_size`

Occurrences: 14

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache=True` is incompa...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...yTorch MegatronBERT model."""  import math import warnings from dataclasses import dataclass from typing imp...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `word`

Occurrences: 2

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_megatron_bert.py_docs.md)

### `word_embeddings`

Occurrences: 7

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_megatron_bert.py_docs.md)

