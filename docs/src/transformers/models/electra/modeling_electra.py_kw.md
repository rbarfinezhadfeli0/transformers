# Keywords: modeling_electra.py

**File**: `src/transformers/models/electra/modeling_electra.py`
**Keywords extracted**: 269

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...sEntropyLoss, MSELoss  from ...activations import ACT2FN, get_activation from ...cache_utils import Cache,...

[View in documentation](modeling_electra.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...ClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_electra.py_docs.md)

### `AutoTokenizer`

Occurrences: 5

Context: ...> from transformers import ElectraForPreTraining, AutoTokenizer         >>> import torch          >>> discriminat...

[View in documentation](modeling_electra.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 3

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations i...

[View in documentation](modeling_electra.py_docs.md)

### `BaseModelOutputWithCrossAttentions`

Occurrences: 2

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithCrossAttentions,     BaseModelOutputWithPastAndCrossAttentions,  ...

[View in documentation](modeling_electra.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 5

Context: ...ort (     BaseModelOutputWithCrossAttentions,     BaseModelOutputWithPastAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Maske...

[View in documentation](modeling_electra.py_docs.md)

### `BertAttention`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertAttention with Bert->Electra,BERT->ELECTRA class ElectraAtt...

[View in documentation](modeling_electra.py_docs.md)

### `BertCrossAttention`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertCrossAttention with Bert->Electra class ElectraCrossAttention(nn...

[View in documentation](modeling_electra.py_docs.md)

### `BertEmbeddings`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertEmbeddings.forward     def forward(         self,         in...

[View in documentation](modeling_electra.py_docs.md)

### `BertEncoder`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertEncoder with Bert->Electra class ElectraEncoder(nn.Module...

[View in documentation](modeling_electra.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate class ElectraIntermediate(nn.Module):     def __i...

[View in documentation](modeling_electra.py_docs.md)

### `BertLayer`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertLayer with Bert->Electra class ElectraLayer(GradientChe...

[View in documentation](modeling_electra.py_docs.md)

### `BertModel`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertModel._create_attention_masks     def _create_attention...

[View in documentation](modeling_electra.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput class ElectraOutput(nn.Module):     def __init__(...

[View in documentation](modeling_electra.py_docs.md)

### `BertSelfAttention`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfAttention with Bert->Electra class ElectraSelfAttention(nn....

[View in documentation](modeling_electra.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfOutput class ElectraSelfOutput(nn.Module):     def __ini...

[View in documentation](modeling_electra.py_docs.md)

### `Cache`

Occurrences: 6

Context: ...ACT2FN, get_activation from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_electra.py_docs.md)

### `Callable`

Occurrences: 4

Context: ...ch ELECTRA model."""  from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_electra.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 6

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ...activations import ACT2FN, get_...

[View in documentation](modeling_electra.py_docs.md)

### `DynamicCache`

Occurrences: 4

Context: ... get_activation from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_electra.py_docs.md)

### `ElectraAttention`

Occurrences: 3

Context: ...tAttention with Bert->Electra,BERT->ELECTRA class ElectraAttention(nn.Module):     def __init__(self, config, is_cau...

[View in documentation](modeling_electra.py_docs.md)

### `ElectraClassificationHead`

Occurrences: 2

Context: ...rn attention_mask, encoder_attention_mask   class ElectraClassificationHead(nn.Module):     """Head for sentence-level classi...

[View in documentation](modeling_electra.py_docs.md)

### `ElectraConfig`

Occurrences: 7

Context: ...k_model_inputs from .configuration_electra import ElectraConfig   logger = logging.get_logger(__name__)   class E...

[View in documentation](modeling_electra.py_docs.md)

### `ElectraCrossAttention`

Occurrences: 3

Context: ..._bert.BertCrossAttention with Bert->Electra class ElectraCrossAttention(nn.Module):     def __init__(self, config, is_cau...

[View in documentation](modeling_electra.py_docs.md)

### `ElectraDiscriminatorPredictions`

Occurrences: 2

Context: ..._values if use_cache else None,         )   class ElectraDiscriminatorPredictions(nn.Module):     """Prediction module for the disc...

[View in documentation](modeling_electra.py_docs.md)

### `ElectraEmbeddings`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class ElectraEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_electra.py_docs.md)

### `ElectraEncoder`

Occurrences: 2

Context: ...odeling_bert.BertEncoder with Bert->Electra class ElectraEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_electra.py_docs.md)

### `ElectraForCausalLM`

Occurrences: 5

Context: ... head on top for CLM fine-tuning.     """ ) class ElectraForCausalLM(ElectraPreTrainedModel, GenerationMixin):     _ti...

[View in documentation](modeling_electra.py_docs.md)

### `ElectraForMaskedLM`

Occurrences: 2

Context: ...he masked language modeling task.     """ ) class ElectraForMaskedLM(ElectraPreTrainedModel):     _tied_weights_keys =...

[View in documentation](modeling_electra.py_docs.md)

### `ElectraForMultipleChoice`

Occurrences: 2

Context: ...tes.attentions,         )   @auto_docstring class ElectraForMultipleChoice(ElectraPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_electra.py_docs.md)

### `ElectraForPreTraining`

Occurrences: 5

Context: ...string(     custom_intro="""     Output type of [`ElectraForPreTraining`].     """ ) class ElectraForPreTrainingOutput(Mo...

[View in documentation](modeling_electra.py_docs.md)

### `ElectraForPreTrainingOutput`

Occurrences: 3

Context: ...ype of [`ElectraForPreTraining`].     """ ) class ElectraForPreTrainingOutput(ModelOutput):     r"""     loss (*optional*, retu...

[View in documentation](modeling_electra.py_docs.md)

### `ElectraForQuestionAnswering`

Occurrences: 2

Context: ...tes.attentions,         )   @auto_docstring class ElectraForQuestionAnswering(ElectraPreTrainedModel):     config_class = Elect...

[View in documentation](modeling_electra.py_docs.md)

### `ElectraForSequenceClassification`

Occurrences: 2

Context: ...oled output) e.g. for GLUE tasks.     """ ) class ElectraForSequenceClassification(ElectraPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_electra.py_docs.md)

### `ElectraForTokenClassification`

Occurrences: 2

Context: ...or may be loaded into this model.     """ ) class ElectraForTokenClassification(ElectraPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_electra.py_docs.md)

### `ElectraGeneratorPredictions`

Occurrences: 3

Context: ...tates).squeeze(-1)          return logits   class ElectraGeneratorPredictions(nn.Module):     """Prediction module for the gene...

[View in documentation](modeling_electra.py_docs.md)

### `ElectraIntermediate`

Occurrences: 2

Context: ....models.bert.modeling_bert.BertIntermediate class ElectraIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_electra.py_docs.md)

### `ElectraLayer`

Occurrences: 3

Context: ....modeling_bert.BertLayer with Bert->Electra class ElectraLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_electra.py_docs.md)

### `ElectraModel`

Occurrences: 9

Context: ...orch.FloatTensor]] = None   @auto_docstring class ElectraModel(ElectraPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_electra.py_docs.md)

### `ElectraOutput`

Occurrences: 2

Context: ...ormers.models.bert.modeling_bert.BertOutput class ElectraOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_electra.py_docs.md)

### `ElectraPreTrainedModel`

Occurrences: 10

Context: ...     return hidden_states   @auto_docstring class ElectraPreTrainedModel(PreTrainedModel):     config_class = ElectraConfi...

[View in documentation](modeling_electra.py_docs.md)

### `ElectraSelfAttention`

Occurrences: 3

Context: ...g_bert.BertSelfAttention with Bert->Electra class ElectraSelfAttention(nn.Module):     def __init__(self, config, is_cau...

[View in documentation](modeling_electra.py_docs.md)

### `ElectraSelfOutput`

Occurrences: 2

Context: ...rs.models.bert.modeling_bert.BertSelfOutput class ElectraSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_electra.py_docs.md)

### `ElectraSequenceSummary`

Occurrences: 2

Context: ...ng_xlm.XLMSequenceSummary with XLM->Electra class ElectraSequenceSummary(nn.Module):     r"""     Compute a single vector ...

[View in documentation](modeling_electra.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...n from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_electra.py_docs.md)

### `FloatTensor`

Occurrences: 25

Context: ...or] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past_key_values_length: int = 0,...

[View in documentation](modeling_electra.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...masking_utils import create_bidirectional...

[View in documentation](modeling_electra.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_electra.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... 2019 The Google AI Language Team Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_electra.py_docs.md)

### `LayerNorm`

Occurrences: 12

Context: ..._vocab_size, config.embedding_size)          self.LayerNorm = nn.LayerNorm(config.embedding_size, eps=config....

[View in documentation](modeling_electra.py_docs.md)

### `LongTensor`

Occurrences: 14

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modeling_electra.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...ly_chunking_to_forward from ...utils import (     ModelOutput,     TransformersKwargs,     auto_docstring,     ...

[View in documentation](modeling_electra.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([ElectraLayer(config, layer_idx=i) for i in range...

[View in documentation](modeling_electra.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...utputWithCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_electra.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...ntion module of PyTorch >=1.1.0             raise NotImplementedError          self.summary = nn.Identity()         if ...

[View in documentation](modeling_electra.py_docs.md)

### `Optional`

Occurrences: 95

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_electra.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...py...

[View in documentation](modeling_electra.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_electra.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...rmissions and # limitations under the License. """PyTorch ELECTRA model."""  from collections.abc import Ca...

[View in documentation](modeling_electra.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_electra.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_electra.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ... scores of the head (scores for each token before SoftMax).     """      loss: Optional[torch.FloatTensor] ...

[View in documentation](modeling_electra.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_electra.py_docs.md)

### `TransformersKwargs`

Occurrences: 15

Context: ...rward from ...utils import (     ModelOutput,     TransformersKwargs,     auto_docstring,     logging, ) from ...utils...

[View in documentation](modeling_electra.py_docs.md)

### `Unpack`

Occurrences: 15

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_electra.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_electra.py_docs.md)

### `__init__`

Occurrences: 42

Context: ..., position and token_type embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_electra.py_docs.md)

### `_create_attention_masks`

Occurrences: 3

Context: ...    attention_mask, encoder_attention_mask = self._create_attention_masks(             attention_mask=attention_mask,      ...

[View in documentation](modeling_electra.py_docs.md)

### `activation_string`

Occurrences: 3

Context: ....Linear(config.hidden_size, num_classes)          activation_string = getattr(config, "summary_activation", None)    ...

[View in documentation](modeling_electra.py_docs.md)

### `active_labels`

Occurrences: 2

Context: ...nce_output.shape[1])[active_loss]                 active_labels = labels[active_loss]                 loss = loss...

[View in documentation](modeling_electra.py_docs.md)

### `active_logits`

Occurrences: 2

Context: ...or_sequence_output.shape[1]) == 1                 active_logits = logits.view(-1, discriminator_sequence_output.s...

[View in documentation](modeling_electra.py_docs.md)

### `active_loss`

Occurrences: 3

Context: ...   if attention_mask is not None:                 active_loss = attention_mask.view(-1, discriminator_sequence_...

[View in documentation](modeling_electra.py_docs.md)

### `add_cross_attention`

Occurrences: 4

Context: ... self.is_decoder = config.is_decoder         self.add_cross_attention = config.add_cross_attention         if self.add_...

[View in documentation](modeling_electra.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...> fake_tokens = tokenizer.tokenize(fake_sentence, add_special_tokens=True)         >>> fake_inputs = tokenizer.encode(...

[View in documentation](modeling_electra.py_docs.md)

### `all_head_size`

Occurrences: 8

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_electra.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ..._utils import Unpack from ...pytorch_utils import apply_chunking_to_forward from ...utils import (     ModelOutput,     Trans...

[View in documentation](modeling_electra.py_docs.md)

### `attention_class`

Occurrences: 2

Context: ...f.is_cross_attention = is_cross_attention         attention_class = ElectraCrossAttention if is_cross_attention els...

[View in documentation](modeling_electra.py_docs.md)

### `attention_head_size`

Occurrences: 9

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_electra.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...osition": cache_position},             )          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_electra.py_docs.md)

### `attention_mask`

Occurrences: 61

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_electra.py_docs.md)

### `attention_output`

Occurrences: 10

Context: ...oss_attention else encoder_attention_mask         attention_output, attn_weights = self.self(             hidden_sta...

[View in documentation](modeling_electra.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 2

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)          self.is_decoder = config.is_decoder    ...

[View in documentation](modeling_electra.py_docs.md)

### `attn_output`

Occurrences: 12

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_electra.py_docs.md)

### `attn_weights`

Occurrences: 15

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_electra.py_docs.md)

### `auto_docstring`

Occurrences: 19

Context: ...rt (     ModelOutput,     TransformersKwargs,     auto_docstring,     logging, ) from ...utils.generic import can_...

[View in documentation](modeling_electra.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...ainedModel):     config_class = ElectraConfig     base_model_prefix = "electra"     supports_gradient_checkpointing =...

[View in documentation](modeling_electra.py_docs.md)

### `batch_size`

Occurrences: 16

Context: ... input_shape = inputs_embeds.size()[:-1]          batch_size, seq_length = input_shape          if position_id...

[View in documentation](modeling_electra.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 4

Context: ...== effective bsz (input_shape[0])                 buffered_token_type_ids = self.token_type_ids.expand(position_ids.shape[0...

[View in documentation](modeling_electra.py_docs.md)

### `cache_position`

Occurrences: 23

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modeling_electra.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...activations import ACT2FN, get_activation from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_electra.py_docs.md)

### `can_return_tuple`

Occurrences: 8

Context: ...ring,     logging, ) from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_electra i...

[View in documentation](modeling_electra.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ... ) from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_electra import ElectraConfig ...

[View in documentation](modeling_electra.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ...dx=None):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_electra.py_docs.md)

### `classifier_dropout`

Occurrences: 8

Context: ...r(config.hidden_size, config.hidden_size)         classifier_dropout = (             config.classifier_dropout if conf...

[View in documentation](modeling_electra.py_docs.md)

### `cls_index`

Occurrences: 14

Context: ...n of all tokens hidden states                 - `"cls_index"` -- Supply a Tensor of classification token posi...

[View in documentation](modeling_electra.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...r the License. """PyTorch ELECTRA model."""  from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_electra.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...lass ElectraPreTrainedModel(PreTrainedModel):     config_class = ElectraConfig     base_model_prefix = "electra"...

[View in documentation](modeling_electra.py_docs.md)

### `configuration_electra`

Occurrences: 1

Context: ...import can_return_tuple, check_model_inputs from .configuration_electra import ElectraConfig   logger = logging.get_logge...

[View in documentation](modeling_electra.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 3

Context: ...port GenerationMixin from ...masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_layers impor...

[View in documentation](modeling_electra.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: .....masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_electra.py_docs.md)

### `cross_attention_cache`

Occurrences: 3

Context: ...ttentions             key_layer = past_key_values.cross_attention_cache.layers[self.layer_idx].keys             value_lay...

[View in documentation](modeling_electra.py_docs.md)

### `cross_attention_output`

Occurrences: 2

Context: ...s_attention=True`"                 )              cross_attention_output, _ = self.crossattention(                 self_at...

[View in documentation](modeling_electra.py_docs.md)

### `cross_attentions`

Occurrences: 4

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_layer = past_key_values.cross_att...

[View in documentation](modeling_electra.py_docs.md)

### `current_past_key_values`

Occurrences: 3

Context: ...ve a simple dynamic cache for example             current_past_key_values = past_key_values             if isinstance(past_...

[View in documentation](modeling_electra.py_docs.md)

### `custom_intro`

Occurrences: 6

Context: ...ttention,     }   @dataclass @auto_docstring(     custom_intro="""     Output type of [`ElectraForPreTraining`]....

[View in documentation](modeling_electra.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_electra.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_electra.py_docs.md)

### `dense_prediction`

Occurrences: 2

Context: ... = get_activation(config.hidden_act)         self.dense_prediction = nn.Linear(config.hidden_size, 1)         self.c...

[View in documentation](modeling_electra.py_docs.md)

### `discriminator_hidden_states`

Occurrences: 22

Context: ...      self.config = config      def forward(self, discriminator_hidden_states):         hidden_states = self.dense(discriminato...

[View in documentation](modeling_electra.py_docs.md)

### `discriminator_outputs`

Occurrences: 2

Context: ...e(fake_sentence, return_tensors="pt")         >>> discriminator_outputs = discriminator(fake_inputs)         >>> predicti...

[View in documentation](modeling_electra.py_docs.md)

### `discriminator_predictions`

Occurrences: 2

Context: ... self.electra = ElectraModel(config)         self.discriminator_predictions = ElectraDiscriminatorPredictions(config)        ...

[View in documentation](modeling_electra.py_docs.md)

### `discriminator_sequence_output`

Occurrences: 9

Context: ...ict=True,             **kwargs,         )         discriminator_sequence_output = discriminator_hidden_states[0]          logits ...

[View in documentation](modeling_electra.py_docs.md)

### `eager_attention_forward`

Occurrences: 4

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_electra.py_docs.md)

### `embedding_output`

Occurrences: 10

Context: ...lues_length + seq_length, device=device)          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_electra.py_docs.md)

### `embedding_size`

Occurrences: 12

Context: ...beddings = nn.Embedding(config.vocab_size, config.embedding_size, padding_idx=config.pad_token_id)         self.po...

[View in documentation](modeling_electra.py_docs.md)

### `embeddings_project`

Occurrences: 3

Context: ...ding_size != config.hidden_size:             self.embeddings_project = nn.Linear(config.embedding_size, config.hidden_...

[View in documentation](modeling_electra.py_docs.md)

### `encoder_attention_mask`

Occurrences: 21

Context: ...ates: Optional[torch.FloatTensor] = None,         encoder_attention_mask: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_electra.py_docs.md)

### `encoder_hidden_states`

Occurrences: 25

Context: ...elf,         hidden_states: torch.Tensor,         encoder_hidden_states: Optional[torch.FloatTensor] = None,         atte...

[View in documentation](modeling_electra.py_docs.md)

### `encoder_outputs`

Occurrences: 3

Context: ...st_key_values=past_key_values,         )          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_electra.py_docs.md)

### `end_logits`

Occurrences: 6

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_electra.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_electra.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...positions: Optional[torch.Tensor] = None,         end_positions: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modeling_electra.py_docs.md)

### `fake_inputs`

Occurrences: 2

Context: ...ke_sentence, add_special_tokens=True)         >>> fake_inputs = tokenizer.encode(fake_sentence, return_tensors=...

[View in documentation](modeling_electra.py_docs.md)

### `fake_sentence`

Occurrences: 3

Context: ...ck brown fox jumps over the lazy dog"         >>> fake_sentence = "The quick brown fox fake over the lazy dog"   ...

[View in documentation](modeling_electra.py_docs.md)

### `fake_tokens`

Occurrences: 2

Context: ...ck brown fox fake over the lazy dog"          >>> fake_tokens = tokenizer.tokenize(fake_sentence, add_special_t...

[View in documentation](modeling_electra.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_electra.py_docs.md)

### `first_dropout`

Occurrences: 3

Context: ...ctivation_string else nn.Identity()          self.first_dropout = nn.Identity()         if hasattr(config, "summa...

[View in documentation](modeling_electra.py_docs.md)

### `forward`

Occurrences: 22

Context: ...sformers.models.bert.modeling_bert.BertEmbeddings.forward     def forward(         self,         input_ids:...

[View in documentation](modeling_electra.py_docs.md)

### `from`

Occurrences: 32

Context: ... under the License. """PyTorch ELECTRA model."""  from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_electra.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...        >>> discriminator = ElectraForPreTraining.from_pretrained("google/electra-base-discriminator")         >>> ...

[View in documentation](modeling_electra.py_docs.md)

### `full_like`

Occurrences: 1

Context: ..._index is None:                 cls_index = torch.full_like(                     hidden_states[..., :1, :],  ...

[View in documentation](modeling_electra.py_docs.md)

### `generator_hidden_states`

Occurrences: 6

Context: ...ze, config.embedding_size)      def forward(self, generator_hidden_states):         hidden_states = self.dense(generator_hi...

[View in documentation](modeling_electra.py_docs.md)

### `generator_lm_head`

Occurrences: 10

Context: ...ectraPreTrainedModel):     _tied_weights_keys = {"generator_lm_head.weight": "electra.embeddings.word_embeddings.weig...

[View in documentation](modeling_electra.py_docs.md)

### `generator_predictions`

Occurrences: 4

Context: ... self.electra = ElectraModel(config)         self.generator_predictions = ElectraGeneratorPredictions(config)          se...

[View in documentation](modeling_electra.py_docs.md)

### `generator_sequence_output`

Occurrences: 2

Context: ...ict=True,             **kwargs,         )         generator_sequence_output = generator_hidden_states[0]          prediction_...

[View in documentation](modeling_electra.py_docs.md)

### `get_activation`

Occurrences: 5

Context: ...Loss, MSELoss  from ...activations import ACT2FN, get_activation from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_electra.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_electra.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...n_electra import ElectraConfig   logger = logging.get_logger(__name__)   class ElectraEmbeddings(nn.Module):  ...

[View in documentation](modeling_electra.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.generator_lm_head     ...

[View in documentation](modeling_electra.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modeling_electra.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...config)         self.config = config         self.gradient_checkpointing = False         # Initialize weights and apply fi...

[View in documentation](modeling_electra.py_docs.md)

### `hidden_act`

Occurrences: 4

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_electra.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is...

[View in documentation](modeling_electra.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.attention_head_size)   ...

[View in documentation](modeling_electra.py_docs.md)

### `hidden_size`

Occurrences: 37

Context: ...ne):         super().__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr...

[View in documentation](modeling_electra.py_docs.md)

### `hidden_states`

Occurrences: 78

Context: ...layer_idx      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_electra.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_electra.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_electra.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...              config=self.config,                 input_embeds=embedding_output,                 attention_mask=...

[View in documentation](modeling_electra.py_docs.md)

### `input_ids`

Occurrences: 39

Context: ...gs.forward     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         token...

[View in documentation](modeling_electra.py_docs.md)

### `input_shape`

Occurrences: 11

Context: ...or:         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_electra.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_electra.py_docs.md)

### `inputs_embeds`

Occurrences: 40

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_electra.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_electra.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_electra.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_electra.py_docs.md)

### `is_causal`

Occurrences: 11

Context: ...ention(nn.Module):     def __init__(self, config, is_causal=False, layer_idx=None):         super().__init__(...

[View in documentation](modeling_electra.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ...__(self, config, is_causal=False, layer_idx=None, is_cross_attention=False):         super().__init__()         self.i...

[View in documentation](modeling_electra.py_docs.md)

### `is_decoder`

Occurrences: 12

Context: ...onfig.attention_probs_dropout_prob)          self.is_decoder = config.is_decoder         self.is_causal = is_c...

[View in documentation](modeling_electra.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ... encoder_hidden_states is not None or self.config.is_encoder_decoder                 else DynamicCache(config=self.con...

[View in documentation](modeling_electra.py_docs.md)

### `is_updated`

Occurrences: 4

Context: ...es).view(*q_input_shape).transpose(1, 2)          is_updated = past_key_values.is_updated.get(self.layer_idx) ...

[View in documentation](modeling_electra.py_docs.md)

### `key_layer`

Occurrences: 9

Context: ...ates).view(*hidden_shape).transpose(1, 2)         key_layer = self.key(hidden_states).view(*hidden_shape).tra...

[View in documentation](modeling_electra.py_docs.md)

### `kv_input_shape`

Occurrences: 3

Context: ...z, tgt_len, -1, self.attention_head_size)         kv_input_shape = (bsz, src_len, -1, self.attention_head_size)   ...

[View in documentation](modeling_electra.py_docs.md)

### `last_dropout`

Occurrences: 3

Context: ...opout(config.summary_first_dropout)          self.last_dropout = nn.Identity()         if hasattr(config, "summa...

[View in documentation](modeling_electra.py_docs.md)

### `last_hidden_state`

Occurrences: 4

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_electra.py_docs.md)

### `layer_idx`

Occurrences: 21

Context: ...:     def __init__(self, config, is_causal=False, layer_idx=None):         super().__init__()         if conf...

[View in documentation](modeling_electra.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...OutputWithPastAndCrossAttentions]:         for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_electra.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ... = nn.LayerNorm(config.embedding_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_electra.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...ttention_output = cross_attention_output          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_electra.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_electra.py_docs.md)

### `loss_fct`

Occurrences: 19

Context: ...fig.problem_type == "regression":                 loss_fct = MSELoss()                 if self.num_labels ==...

[View in documentation](modeling_electra.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_electra.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_bidirectional_mask, create_causal_m...

[View in documentation](modeling_electra.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.embedding_size)         self.token_type_e...

[View in documentation](modeling_electra.py_docs.md)

### `modeling_bert`

Occurrences: 11

Context: ...    )      # Copied from transformers.models.bert.modeling_bert.BertEmbeddings.forward     def forward(         s...

[View in documentation](modeling_electra.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...te_bidirectional_mask, create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_electra.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithCrossAttentions, ...

[View in documentation](modeling_electra.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_electra.py_docs.md)

### `modeling_xlm`

Occurrences: 1

Context: ... return x   # Copied from transformers.models.xlm.modeling_xlm.XLMSequenceSummary with XLM->Electra class Electr...

[View in documentation](modeling_electra.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_electra.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...ator_lm_head      def set_output_embeddings(self, new_embeddings):         self.generator_lm_head = new_embeddings...

[View in documentation](modeling_electra.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_electra.py_docs.md)

### `num_choices`

Occurrences: 8

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modeling_electra.py_docs.md)

### `num_classes`

Occurrences: 3

Context: ...labels and config.num_labels > 0:                 num_classes = config.num_labels             else:            ...

[View in documentation](modeling_electra.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...aLayer(config, layer_idx=i) for i in range(config.num_hidden_layers)])      def forward(         self,         hidden...

[View in documentation](modeling_electra.py_docs.md)

### `num_labels`

Occurrences: 21

Context: ...f.out_proj = nn.Linear(config.hidden_size, config.num_labels)      def forward(self, features, **kwargs):     ...

[View in documentation](modeling_electra.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...out = nn.Dropout(classifier_dropout)         self.out_proj = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_electra.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...b_size, config.embedding_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_electra.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ...bedding(config.vocab_size, config.embedding_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_electra.py_docs.md)

### `past_key_values`

Occurrences: 46

Context: ...mask: Optional[torch.FloatTensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_electra.py_docs.md)

### `past_key_values_length`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         past_key_values_length: int = 0,     ) -> torch.Tensor:         if input...

[View in documentation](modeling_electra.py_docs.md)

### `pooled_output`

Occurrences: 2

Context: ..._output = discriminator_hidden_states[0]          pooled_output = self.sequence_summary(sequence_output)         ...

[View in documentation](modeling_electra.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_electra.py_docs.md)

### `position_ids`

Occurrences: 42

Context: ...nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_electra.py_docs.md)

### `post_init`

Occurrences: 8

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_electra.py_docs.md)

### `prediction_logits`

Occurrences: 1

Context: ...       >>> outputs = model(**inputs)          >>> prediction_logits = outputs.logits         ```"""         if labels...

[View in documentation](modeling_electra.py_docs.md)

### `prediction_scores`

Occurrences: 5

Context: ...ence_output = generator_hidden_states[0]          prediction_scores = self.generator_predictions(generator_sequence_o...

[View in documentation](modeling_electra.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_electra.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import apply_...

[View in documentation](modeling_electra.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...el from ...processing_utils import Unpack from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_electra.py_docs.md)

### `q_input_shape`

Occurrences: 2

Context: ...src_len = encoder_hidden_states.shape[1]          q_input_shape = (bsz, tgt_len, -1, self.attention_head_size)   ...

[View in documentation](modeling_electra.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ... self.electra = ElectraModel(config)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_electra.py_docs.md)

### `query_layer`

Occurrences: 4

Context: ...ention_head_size)          # get all proj         query_layer = self.query(hidden_states).view(*hidden_shape).t...

[View in documentation](modeling_electra.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_electra.py_docs.md)

### `reshaped_logits`

Occurrences: 3

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_electra.py_docs.md)

### `return_dict`

Occurrences: 7

Context: ...         inputs_embeds=inputs_embeds,             return_dict=True,             **kwargs,         )          se...

[View in documentation](modeling_electra.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...>>> fake_inputs = tokenizer.encode(fake_sentence, return_tensors="pt")         >>> discriminator_outputs = discrim...

[View in documentation](modeling_electra.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...        current_past_key_values = past_key_values.self_attention_cache              # save all key/value_layer to cache ...

[View in documentation](modeling_electra.py_docs.md)

### `self_attention_output`

Occurrences: 3

Context: ...ersKwargs],     ) -> tuple[torch.Tensor]:         self_attention_output, _ = self.attention(             hidden_states,  ...

[View in documentation](modeling_electra.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...tates (`torch.FloatTensor` of shape `[batch_size, seq_len, hidden_size]`):                 The hidden state...

[View in documentation](modeling_electra.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = ElectraAttention(con...

[View in documentation](modeling_electra.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ... = inputs_embeds.size()[:-1]          batch_size, seq_length = input_shape          if position_ids is None:  ...

[View in documentation](modeling_electra.py_docs.md)

### `sequence_length`

Occurrences: 9

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length)`):         Prediction scores of the head (scores...

[View in documentation](modeling_electra.py_docs.md)

### `sequence_output`

Occurrences: 6

Context: ...ct=True,             **kwargs,         )          sequence_output = discriminator_hidden_states[0]         logits =...

[View in documentation](modeling_electra.py_docs.md)

### `sequence_summary`

Occurrences: 2

Context: ... self.electra = ElectraModel(config)         self.sequence_summary = ElectraSequenceSummary(config)         self.cla...

[View in documentation](modeling_electra.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_electra.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...):         return self.generator_lm_head      def set_output_embeddings(self, word_embeddings):         self.generator_lm...

[View in documentation](modeling_electra.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_electra.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_electra.py_docs.md)

### `src_len`

Occurrences: 2

Context: ...  bsz, tgt_len = hidden_states.shape[:-1]         src_len = encoder_hidden_states.shape[1]          q_input...

[View in documentation](modeling_electra.py_docs.md)

### `start_logits`

Occurrences: 7

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_electra.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_electra.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...ts_embeds: Optional[torch.Tensor] = None,         start_positions: Optional[torch.Tensor] = None,         end_posit...

[View in documentation](modeling_electra.py_docs.md)

### `summary_activation`

Occurrences: 2

Context: ...herwise to `config.hidden_size`).             - **summary_activation** (`Optional[str]`) -- Set to `"tanh"` to add a t...

[View in documentation](modeling_electra.py_docs.md)

### `summary_first_dropout`

Occurrences: 4

Context: ...or `None` will add no activation.             - **summary_first_dropout** (`float`) -- Optional dropout probability befor...

[View in documentation](modeling_electra.py_docs.md)

### `summary_last_dropout`

Occurrences: 4

Context: ...re the projection and activation.             - **summary_last_dropout** (`float`)-- Optional dropout probability after ...

[View in documentation](modeling_electra.py_docs.md)

### `summary_proj_to_labels`

Occurrences: 3

Context: ...tion after the vector extraction.             - **summary_proj_to_labels** (`bool`) -- If `True`, the projection outputs t...

[View in documentation](modeling_electra.py_docs.md)

### `summary_type`

Occurrences: 10

Context: ...for the default values it uses):              - **summary_type** (`str`) -- The method to use to make this summa...

[View in documentation](modeling_electra.py_docs.md)

### `summary_use_proj`

Occurrences: 3

Context: ...ed now, use multi-head attention              - **summary_use_proj** (`bool`) -- Add a projection after the vector e...

[View in documentation](modeling_electra.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...ectraConfig     base_model_prefix = "electra"     supports_gradient_checkpointing = True     _supports_flash_attn = True     _suppo...

[View in documentation](modeling_electra.py_docs.md)

### `tgt_len`

Occurrences: 3

Context: ...r]:         # determine input shapes         bsz, tgt_len = hidden_states.shape[:-1]         src_len = enco...

[View in documentation](modeling_electra.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_electra.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...n_embeddings, config.embedding_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.emb...

[View in documentation](modeling_electra.py_docs.md)

### `token_type_ids`

Occurrences: 39

Context: ...     )         self.register_buffer(             "token_type_ids", torch.zeros(self.position_ids.size(), dtype=tor...

[View in documentation](modeling_electra.py_docs.md)

### `torch`

Occurrences: 149

Context: ...aclass from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_electra.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_electra.py_docs.md)

### `total_loss`

Occurrences: 3

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_electra.py_docs.md)

### `transformers`

Occurrences: 14

Context: ...g), persistent=False         )      # Copied from transformers.models.bert.modeling_bert.BertEmbeddings.forward ...

[View in documentation](modeling_electra.py_docs.md)

### `transformers.models.bert.modeling_bert.BertAttention`

Occurrences: 1

Context: ...sor)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertAttention with Bert->Electra,BERT->ELECTRA class ElectraAtt...

[View in documentation](modeling_electra.py_docs.md)

### `transformers.models.bert.modeling_bert.BertCrossAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.bert.modeling_bert.BertCrossAttention with Bert->Electra class ElectraCrossAttention(nn...

[View in documentation](modeling_electra.py_docs.md)

### `transformers.models.bert.modeling_bert.BertEmbeddings.forward`

Occurrences: 1

Context: ...g), persistent=False         )      # Copied from transformers.models.bert.modeling_bert.BertEmbeddings.forward     def forward(         self,         input_ids:...

[View in documentation](modeling_electra.py_docs.md)

### `transformers.models.bert.modeling_bert.BertEncoder`

Occurrences: 1

Context: ...tput)         return layer_output   # Copied from transformers.models.bert.modeling_bert.BertEncoder with Bert->Electra class ElectraEncoder(nn.Module...

[View in documentation](modeling_electra.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...rn attention_output, attn_weights   # Copied from transformers.models.bert.modeling_bert.BertIntermediate class ElectraIntermediate(nn.Module):     def __i...

[View in documentation](modeling_electra.py_docs.md)

### `transformers.models.bert.modeling_bert.BertLayer`

Occurrences: 1

Context: ...sor)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertLayer with Bert->Electra class ElectraLayer(GradientChe...

[View in documentation](modeling_electra.py_docs.md)

### `transformers.models.bert.modeling_bert.BertModel._create_attention_masks`

Occurrences: 1

Context: ...uts.past_key_values,         )      # Copied from transformers.models.bert.modeling_bert.BertModel._create_attention_masks     def _create_attention_masks(         self,   ...

[View in documentation](modeling_electra.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput class ElectraOutput(nn.Module):     def __init__(...

[View in documentation](modeling_electra.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.bert.modeling_bert.BertSelfAttention with Bert->Electra class ElectraSelfAttention(nn....

[View in documentation](modeling_electra.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfOutput`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput class ElectraSelfOutput(nn.Module):     def __ini...

[View in documentation](modeling_electra.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...ddings)         return embeddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_electra.py_docs.md)

### `transformers.models.xlm.modeling_xlm.XLMSequenceSummary`

Occurrences: 1

Context: ...self.out_proj(x)         return x   # Copied from transformers.models.xlm.modeling_xlm.XLMSequenceSummary with XLM->Electra class ElectraSequenceSummary(nn...

[View in documentation](modeling_electra.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.embedding_size)          self.LayerNorm =...

[View in documentation](modeling_electra.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_electra.py_docs.md)

### `use_cache`

Occurrences: 15

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_electra.py_docs.md)

### `value_layer`

Occurrences: 10

Context: ...ates).view(*hidden_shape).transpose(1, 2)         value_layer = self.value(hidden_states).view(*hidden_shape).t...

[View in documentation](modeling_electra.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.embedding_size, padding_idx=config.pad_to...

[View in documentation](modeling_electra.py_docs.md)

### `word`

Occurrences: 2

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_electra.py_docs.md)

### `word_embeddings`

Occurrences: 8

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.embeddin...

[View in documentation](modeling_electra.py_docs.md)

