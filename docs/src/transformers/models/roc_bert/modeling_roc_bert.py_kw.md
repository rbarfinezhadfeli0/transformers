# Keywords: modeling_roc_bert.py

**File**: `src/transformers/models/roc_bert/modeling_roc_bert.py`
**Keywords extracted**: 319

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_roc_bert.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...ClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `AutoTokenizer`

Occurrences: 23

Context: ...ary.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_roc_bert.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions...

[View in documentation](modeling_roc_bert.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 4

Context: ...   BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Maske...

[View in documentation](modeling_roc_bert.py_docs.md)

### `BertAttention`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertAttention with Bert->RoCBert,BERT->ROC_BERT class RoCBertAt...

[View in documentation](modeling_roc_bert.py_docs.md)

### `BertCrossAttention`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertCrossAttention with Bert->RoCBert class RoCBertCrossAttention(nn...

[View in documentation](modeling_roc_bert.py_docs.md)

### `BertEncoder`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertEncoder with Bert->RoCBert class RoCBertEncoder(nn.Module...

[View in documentation](modeling_roc_bert.py_docs.md)

### `BertForMultipleChoice`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertForMultipleChoice.__init__ with Bert->RoCBert,bert->roc_bert     de...

[View in documentation](modeling_roc_bert.py_docs.md)

### `BertForPreTraining`

Occurrences: 2

Context: ...opied from transformers.models.bert.modeling_bert.BertForPreTraining.get_output_embeddings     def get_output_embeddin...

[View in documentation](modeling_roc_bert.py_docs.md)

### `BertForQuestionAnswering`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertForQuestionAnswering.__init__ with Bert->RoCBert,bert->roc_bert     de...

[View in documentation](modeling_roc_bert.py_docs.md)

### `BertForSequenceClassification`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertForSequenceClassification.__init__ with Bert->RoCBert,bert->roc_bert     de...

[View in documentation](modeling_roc_bert.py_docs.md)

### `BertForTokenClassification`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertForTokenClassification.__init__ with Bert->RoCBert,bert->roc_bert     de...

[View in documentation](modeling_roc_bert.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->RoCBert class RoCBertIntermediate(nn.M...

[View in documentation](modeling_roc_bert.py_docs.md)

### `BertLayer`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertLayer with Bert->RoCBert class RoCBertLayer(GradientChe...

[View in documentation](modeling_roc_bert.py_docs.md)

### `BertModel`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.BertModel.get_input_embeddings     def get_input_embeddings...

[View in documentation](modeling_roc_bert.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput with Bert->RoCBert class RoCBertOutput(nn.Module)...

[View in documentation](modeling_roc_bert.py_docs.md)

### `BertPooler`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPooler with Bert->RoCBert class RoCBertPooler(nn.Module)...

[View in documentation](modeling_roc_bert.py_docs.md)

### `BertPredictionHeadTransform`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPredictionHeadTransform with Bert->RoCBert class RoCBertPredictionHeadTra...

[View in documentation](modeling_roc_bert.py_docs.md)

### `BertSelfAttention`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfAttention with Bert->RoCBert class RoCBertSelfAttention(nn....

[View in documentation](modeling_roc_bert.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->RoCBert class RoCBertSelfOutput(nn.Mod...

[View in documentation](modeling_roc_bert.py_docs.md)

### `Cache`

Occurrences: 6

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_roc_bert.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...ch RoCBert model."""  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 7

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_roc_bert.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_roc_bert.py_docs.md)

### `FloatTensor`

Occurrences: 15

Context: ...ch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modeling_roc_bert.py_docs.md)

### `GenerationMixin`

Occurrences: 3

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...masking_utils import create_bidirectional...

[View in documentation](modeling_roc_bert.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_roc_bert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 WeChatAI The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_roc_bert.py_docs.md)

### `LayerNorm`

Occurrences: 13

Context: ...       self.map_inputs_layer = None          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_roc_bert.py_docs.md)

### `LongTensor`

Occurrences: 32

Context: ...ns]:         r"""         input_shape_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([RoCBertLayer(config, layer_idx=i) for i in range...

[View in documentation](modeling_roc_bert.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...utputWithCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_roc_bert.py_docs.md)

### `Optional`

Occurrences: 110

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_roc_bert.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...py...

[View in documentation](modeling_roc_bert.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 34

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_roc_bert.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch RoCBert model."""  from collections.abc import Ca...

[View in documentation](modeling_roc_bert.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_roc_bert.py_docs.md)

### `RoCBertAttention`

Occurrences: 3

Context: ...Attention with Bert->RoCBert,BERT->ROC_BERT class RoCBertAttention(nn.Module):     def __init__(self, config, is_cau...

[View in documentation](modeling_roc_bert.py_docs.md)

### `RoCBertConfig`

Occurrences: 4

Context: ..._model_inputs from .configuration_roc_bert import RoCBertConfig   logger = logging.get_logger(__name__)   class R...

[View in documentation](modeling_roc_bert.py_docs.md)

### `RoCBertCrossAttention`

Occurrences: 3

Context: ..._bert.BertCrossAttention with Bert->RoCBert class RoCBertCrossAttention(nn.Module):     def __init__(self, config, is_cau...

[View in documentation](modeling_roc_bert.py_docs.md)

### `RoCBertEmbeddings`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class RoCBertEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `RoCBertEncoder`

Occurrences: 2

Context: ...odeling_bert.BertEncoder with Bert->RoCBert class RoCBertEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `RoCBertForCausalLM`

Occurrences: 5

Context: ... head on top for CLM fine-tuning.     """ ) class RoCBertForCausalLM(RoCBertPreTrainedModel, GenerationMixin):     _ti...

[View in documentation](modeling_roc_bert.py_docs.md)

### `RoCBertForMaskedLM`

Occurrences: 6

Context: ...uts.attentions,         )   @auto_docstring class RoCBertForMaskedLM(RoCBertPreTrainedModel):     _tied_weights_keys =...

[View in documentation](modeling_roc_bert.py_docs.md)

### `RoCBertForMultipleChoice`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class RoCBertForMultipleChoice(RoCBertPreTrainedModel):     # Copied from transf...

[View in documentation](modeling_roc_bert.py_docs.md)

### `RoCBertForPreTraining`

Occurrences: 4

Context: ...d_lm_loss during the pretraining.     """ ) class RoCBertForPreTraining(RoCBertPreTrainedModel):     _tied_weights_keys =...

[View in documentation](modeling_roc_bert.py_docs.md)

### `RoCBertForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class RoCBertForQuestionAnswering(RoCBertPreTrainedModel):     # Copied from transf...

[View in documentation](modeling_roc_bert.py_docs.md)

### `RoCBertForSequenceClassification`

Occurrences: 2

Context: ...oled output) e.g. for GLUE tasks.     """ ) class RoCBertForSequenceClassification(RoCBertPreTrainedModel):     # Copied from transf...

[View in documentation](modeling_roc_bert.py_docs.md)

### `RoCBertForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class RoCBertForTokenClassification(RoCBertPreTrainedModel):     # Copied from transf...

[View in documentation](modeling_roc_bert.py_docs.md)

### `RoCBertIntermediate`

Occurrences: 2

Context: ...ng_bert.BertIntermediate with Bert->RoCBert class RoCBertIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `RoCBertLMPredictionHead`

Occurrences: 3

Context: ...ert.BertLMPredictionHead with Bert->RoCBert class RoCBertLMPredictionHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `RoCBertLayer`

Occurrences: 4

Context: ....modeling_bert.BertLayer with Bert->RoCBert class RoCBertLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_roc_bert.py_docs.md)

### `RoCBertModel`

Occurrences: 9

Context: ... as an input to the forward pass.     """ ) class RoCBertModel(RoCBertPreTrainedModel):     def __init__(self, c...

[View in documentation](modeling_roc_bert.py_docs.md)

### `RoCBertOnlyMLMHead`

Occurrences: 4

Context: ...ing_bert.BertOnlyMLMHead with Bert->RoCBert class RoCBertOnlyMLMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `RoCBertOutput`

Occurrences: 2

Context: ...modeling_bert.BertOutput with Bert->RoCBert class RoCBertOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `RoCBertPooler`

Occurrences: 2

Context: ...modeling_bert.BertPooler with Bert->RoCBert class RoCBertPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `RoCBertPreTrainedModel`

Occurrences: 10

Context: ... return prediction_scores   @auto_docstring class RoCBertPreTrainedModel(PreTrainedModel):     config_class = RoCBertConfi...

[View in documentation](modeling_roc_bert.py_docs.md)

### `RoCBertPredictionHeadTransform`

Occurrences: 2

Context: ...tPredictionHeadTransform with Bert->RoCBert class RoCBertPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `RoCBertSelfAttention`

Occurrences: 3

Context: ...g_bert.BertSelfAttention with Bert->RoCBert class RoCBertSelfAttention(nn.Module):     def __init__(self, config, is_cau...

[View in documentation](modeling_roc_bert.py_docs.md)

### `RoCBertSelfOutput`

Occurrences: 2

Context: ...ling_bert.BertSelfOutput with Bert->RoCBert class RoCBertSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_roc_bert.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_roc_bert.py_docs.md)

### `TransformersKwargs`

Occurrences: 15

Context: ...rt apply_chunking_to_forward from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic im...

[View in documentation](modeling_roc_bert.py_docs.md)

### `Unpack`

Occurrences: 15

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_roc_bert.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_roc_bert.py_docs.md)

### `__init__`

Occurrences: 48

Context: ...nunciation and token_type embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `_create_attention_masks`

Occurrences: 3

Context: ...    attention_mask, encoder_attention_mask = self._create_attention_masks(             attention_mask=attention_mask,      ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...ossAttention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_roc_bert.py_docs.md)

### `add_cross_attention`

Occurrences: 5

Context: ... self.is_decoder = config.is_decoder         self.add_cross_attention = config.add_cross_attention         if self.add_...

[View in documentation](modeling_roc_bert.py_docs.md)

### `add_pooling_layer`

Occurrences: 7

Context: ...tPreTrainedModel):     def __init__(self, config, add_pooling_layer=True):         r"""         add_pooling_layer (bo...

[View in documentation](modeling_roc_bert.py_docs.md)

### `all_head_size`

Occurrences: 8

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_roc_bert.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ..._utils import Unpack from ...pytorch_utils import apply_chunking_to_forward from ...utils import TransformersKwargs, auto_doc...

[View in documentation](modeling_roc_bert.py_docs.md)

### `as_tuple`

Occurrences: 1

Context: ....input_ids == tokenizer.mask_token_id)[0].nonzero(as_tuple=True)[0]          >>> predicted_token_id = logits...

[View in documentation](modeling_roc_bert.py_docs.md)

### `attack_attention_mask`

Occurrences: 3

Context: ...ation_ids: Optional[torch.Tensor] = None,         attack_attention_mask: Optional[torch.Tensor] = None,         attack_to...

[View in documentation](modeling_roc_bert.py_docs.md)

### `attack_input_ids`

Occurrences: 4

Context: ..._type_ids: Optional[torch.Tensor] = None,         attack_input_ids: Optional[torch.Tensor] = None,         attack_in...

[View in documentation](modeling_roc_bert.py_docs.md)

### `attack_input_pronunciation_ids`

Occurrences: 3

Context: ...shape_ids: Optional[torch.Tensor] = None,         attack_input_pronunciation_ids: Optional[torch.Tensor] = None,         attack_at...

[View in documentation](modeling_roc_bert.py_docs.md)

### `attack_input_shape_ids`

Occurrences: 3

Context: ...input_ids: Optional[torch.Tensor] = None,         attack_input_shape_ids: Optional[torch.Tensor] = None,         attack_in...

[View in documentation](modeling_roc_bert.py_docs.md)

### `attack_inputs`

Occurrences: 3

Context: ...zer("你好，很高兴认识你", return_tensors="pt")         >>> attack_inputs = {}         >>> for key in list(inputs.keys()): ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `attack_output`

Occurrences: 2

Context: ...token_type_ids,                 )                 attack_output = self.roc_bert(                     attack_input...

[View in documentation](modeling_roc_bert.py_docs.md)

### `attack_pooled_output`

Occurrences: 2

Context: ..._pooled_output = labels_output[1]                 attack_pooled_output = attack_output[1]                  pooled_output...

[View in documentation](modeling_roc_bert.py_docs.md)

### `attack_pooled_output_norm`

Occurrences: 3

Context: ...ize(labels_pooled_output, dim=-1)                 attack_pooled_output_norm = torch.nn.functional.normalize(attack_pooled_out...

[View in documentation](modeling_roc_bert.py_docs.md)

### `attack_token_type_ids`

Occurrences: 3

Context: ...tion_mask: Optional[torch.Tensor] = None,         attack_token_type_ids: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_roc_bert.py_docs.md)

### `attention_class`

Occurrences: 2

Context: ...f.is_cross_attention = is_cross_attention         attention_class = RoCBertCrossAttention if is_cross_attention els...

[View in documentation](modeling_roc_bert.py_docs.md)

### `attention_head_size`

Occurrences: 9

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_roc_bert.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...osition": cache_position},             )          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_roc_bert.py_docs.md)

### `attention_mask`

Occurrences: 71

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_roc_bert.py_docs.md)

### `attention_output`

Occurrences: 10

Context: ...oss_attention else encoder_attention_mask         attention_output, attn_weights = self.self(             hidden_sta...

[View in documentation](modeling_roc_bert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 2

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)          self.is_decoder = config.is_decoder    ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `attn_output`

Occurrences: 12

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_roc_bert.py_docs.md)

### `attn_weights`

Occurrences: 15

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_roc_bert.py_docs.md)

### `auto_docstring`

Occurrences: 18

Context: ..._forward from ...utils import TransformersKwargs, auto_docstring, logging from ...utils.generic import can_return_...

[View in documentation](modeling_roc_bert.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...ainedModel):     config_class = RoCBertConfig     base_model_prefix = "roc_bert"     supports_gradient_checkpointing ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `batch_labels`

Occurrences: 3

Context: ...orm, attack_pooled_output_norm.T)                 batch_labels = torch.tensor(list(range(batch_size)), device=de...

[View in documentation](modeling_roc_bert.py_docs.md)

### `batch_size`

Occurrences: 43

Context: ... input_shape = inputs_embeds.size()[:-1]          batch_size, seq_length = input_shape          if position_id...

[View in documentation](modeling_roc_bert.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 4

Context: ...== effective bsz (input_shape[0])                 buffered_token_type_ids = self.token_type_ids.expand(position_ids.shape[0...

[View in documentation](modeling_roc_bert.py_docs.md)

### `cache_position`

Occurrences: 25

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modeling_roc_bert.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_roc_bert.py_docs.md)

### `can_generate`

Occurrences: 1

Context: ...tention_mask,         }      @classmethod     def can_generate(cls) -> bool:         """         Legacy correcti...

[View in documentation](modeling_roc_bert.py_docs.md)

### `can_return_tuple`

Occurrences: 8

Context: ...o_docstring, logging from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_roc_bert ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ng from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_roc_bert import RoCBertConfig...

[View in documentation](modeling_roc_bert.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ...dx=None):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_roc_bert.py_docs.md)

### `classifier_dropout`

Occurrences: 12

Context: ...     self.roc_bert = RoCBertModel(config)         classifier_dropout = (             config.classifier_dropout if conf...

[View in documentation](modeling_roc_bert.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...r the License. """PyTorch RoCBert model."""  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_roc_bert.py_docs.md)

### `concat_input`

Occurrences: 1

Context: ...le_shape = config.enable_shape          if config.concat_input:             input_dim = config.hidden_size      ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...lass RoCBertPreTrainedModel(PreTrainedModel):     config_class = RoCBertConfig     base_model_prefix = "roc_bert...

[View in documentation](modeling_roc_bert.py_docs.md)

### `configuration_roc_bert`

Occurrences: 1

Context: ...import can_return_tuple, check_model_inputs from .configuration_roc_bert import RoCBertConfig   logger = logging.get_logge...

[View in documentation](modeling_roc_bert.py_docs.md)

### `contrastive_loss`

Occurrences: 2

Context: ...ange(batch_size)), device=device)                 contrastive_loss = (                     loss_fct(100 * sim_matrix...

[View in documentation](modeling_roc_bert.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 3

Context: ...port GenerationMixin from ...masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_layers impor...

[View in documentation](modeling_roc_bert.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: .....masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_roc_bert.py_docs.md)

### `cross_attention_cache`

Occurrences: 3

Context: ...ttentions             key_layer = past_key_values.cross_attention_cache.layers[self.layer_idx].keys             value_lay...

[View in documentation](modeling_roc_bert.py_docs.md)

### `cross_attention_output`

Occurrences: 2

Context: ...s_attention=True`"                 )              cross_attention_output, _ = self.crossattention(                 self_at...

[View in documentation](modeling_roc_bert.py_docs.md)

### `cross_attentions`

Occurrences: 4

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_layer = past_key_values.cross_att...

[View in documentation](modeling_roc_bert.py_docs.md)

### `current_past_key_values`

Occurrences: 3

Context: ...ve a simple dynamic cache for example             current_past_key_values = past_key_values             if isinstance(past_...

[View in documentation](modeling_roc_bert.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...  init.zeros_(module.bias)   @auto_docstring(     custom_intro="""      The model can behave as an encoder (with...

[View in documentation](modeling_roc_bert.py_docs.md)

### `decoder_input_ids`

Occurrences: 1

Context: ...         **model_kwargs,         )          # cut decoder_input_ids if past_key_values is used         if past_key_va...

[View in documentation](modeling_roc_bert.py_docs.md)

### `dummy_token`

Occurrences: 4

Context: ...s((attention_mask.shape[0], 1))], dim=-1)         dummy_token = torch.full(             (effective_batch_size, ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `eager_attention_forward`

Occurrences: 4

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_roc_bert.py_docs.md)

### `effective_batch_size`

Occurrences: 2

Context: ... ):         input_shape = input_ids.shape         effective_batch_size = input_shape[0]          #  add a dummy token   ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `embedding_in`

Occurrences: 19

Context: ...eddings)              denominator = 1             embedding_in = torch.clone(embeddings)             if self.ena...

[View in documentation](modeling_roc_bert.py_docs.md)

### `embedding_output`

Occurrences: 8

Context: ...lues_length + seq_length, device=device)          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_roc_bert.py_docs.md)

### `embedding_pronunciation`

Occurrences: 4

Context: ...ut_pronunciation_ids is not None:                 embedding_pronunciation = self.pronunciation_embed(input_pronunciation_id...

[View in documentation](modeling_roc_bert.py_docs.md)

### `embedding_shape`

Occurrences: 4

Context: ... and input_shape_ids is not None:                 embedding_shape = self.shape_embed(input_shape_ids)              ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `embedding_size`

Occurrences: 2

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `embedding_word`

Occurrences: 1

Context: ...nputs_embeds = self.word_embeddings(input_ids)  # embedding_word             device = inputs_embeds.device        ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `enable_pronunciation`

Occurrences: 5

Context: ...ype_vocab_size, config.hidden_size)          self.enable_pronunciation = config.enable_pronunciation         self.enable...

[View in documentation](modeling_roc_bert.py_docs.md)

### `enable_shape`

Occurrences: 5

Context: ...iation = config.enable_pronunciation         self.enable_shape = config.enable_shape          if config.concat_i...

[View in documentation](modeling_roc_bert.py_docs.md)

### `encoder_attention_mask`

Occurrences: 24

Context: ...ates: Optional[torch.FloatTensor] = None,         encoder_attention_mask: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_roc_bert.py_docs.md)

### `encoder_hidden_states`

Occurrences: 28

Context: ...elf,         hidden_states: torch.Tensor,         encoder_hidden_states: Optional[torch.FloatTensor] = None,         atte...

[View in documentation](modeling_roc_bert.py_docs.md)

### `encoder_outputs`

Occurrences: 3

Context: ...st_key_values=past_key_values,         )          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `end_logits`

Occurrences: 6

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...positions: Optional[torch.Tensor] = None,         end_positions: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modeling_roc_bert.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_roc_bert.py_docs.md)

### `forward`

Occurrences: 22

Context: ...             persistent=False,         )      def forward(         self,         input_ids=None,         in...

[View in documentation](modeling_roc_bert.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("weiweishi/roc-bert-base-zh")         >>> model =...

[View in documentation](modeling_roc_bert.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ... transformers.models.bert.modeling_bert.BertModel.get_input_embeddings     def get_input_embeddings(self):         retur...

[View in documentation](modeling_roc_bert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._roc_bert import RoCBertConfig   logger = logging.get_logger(__name__)   class RoCBertEmbeddings(nn.Module):  ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `get_output_embeddings`

Occurrences: 6

Context: ...mers.models.bert.modeling_bert.BertForPreTraining.get_output_embeddings     def get_output_embeddings(self):         retu...

[View in documentation](modeling_roc_bert.py_docs.md)

### `get_pronunciation_embeddings`

Occurrences: 1

Context: ... self.embeddings.word_embeddings = value      def get_pronunciation_embeddings(self):         return self.embeddings.pronunciati...

[View in documentation](modeling_roc_bert.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modeling_roc_bert.py_docs.md)

### `get_shape_embeddings`

Occurrences: 1

Context: ...f.embeddings.pronunciation_embed = value      def get_shape_embeddings(self):         return self.embeddings.shape_embed...

[View in documentation](modeling_roc_bert.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...config)         self.config = config         self.gradient_checkpointing = False          self.embeddings = RoCBertEmbeddi...

[View in documentation](modeling_roc_bert.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_roc_bert.py_docs.md)

### `hidden_dim`

Occurrences: 2

Context: ...uts_layer(embedding_in)  # batch_size * seq_len * hidden_dim              token_type_embeddings = self.token_t...

[View in documentation](modeling_roc_bert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 6

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is...

[View in documentation](modeling_roc_bert.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.attention_head_size)   ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `hidden_size`

Occurrences: 35

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.pr...

[View in documentation](modeling_roc_bert.py_docs.md)

### `hidden_states`

Occurrences: 72

Context: ...layer_idx      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_roc_bert.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_roc_bert.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_roc_bert.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_roc_bert.py_docs.md)

### `input_dim`

Occurrences: 4

Context: ...hape          if config.concat_input:             input_dim = config.hidden_size             if self.enable_p...

[View in documentation](modeling_roc_bert.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...              config=self.config,                 input_embeds=embedding_output,                 attention_mask=...

[View in documentation](modeling_roc_bert.py_docs.md)

### `input_ids`

Occurrences: 56

Context: ...        )      def forward(         self,         input_ids=None,         input_shape_ids=None,         input...

[View in documentation](modeling_roc_bert.py_docs.md)

### `input_pronunciation_ids`

Occurrences: 63

Context: ...t_ids=None,         input_shape_ids=None,         input_pronunciation_ids=None,         token_type_ids=None,         positi...

[View in documentation](modeling_roc_bert.py_docs.md)

### `input_shape`

Occurrences: 15

Context: ... ):         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_roc_bert.py_docs.md)

### `input_shape_ids`

Occurrences: 62

Context: ...rd(         self,         input_ids=None,         input_shape_ids=None,         input_pronunciation_ids=None,      ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_roc_bert.py_docs.md)

### `inputs_embeds`

Occurrences: 44

Context: ...type_ids=None,         position_ids=None,         inputs_embeds=None,         past_key_values_length=0,     ):   ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_roc_bert.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `is_causal`

Occurrences: 11

Context: ...ention(nn.Module):     def __init__(self, config, is_causal=False, layer_idx=None):         super().__init__(...

[View in documentation](modeling_roc_bert.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ...__(self, config, is_causal=False, layer_idx=None, is_cross_attention=False):         super().__init__()         self.i...

[View in documentation](modeling_roc_bert.py_docs.md)

### `is_decoder`

Occurrences: 16

Context: ...onfig.attention_probs_dropout_prob)          self.is_decoder = config.is_decoder         self.is_causal = is_c...

[View in documentation](modeling_roc_bert.py_docs.md)

### `is_updated`

Occurrences: 4

Context: ...es).view(*q_input_shape).transpose(1, 2)          is_updated = past_key_values.is_updated.get(self.layer_idx) ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `key_layer`

Occurrences: 9

Context: ...ates).view(*hidden_shape).transpose(1, 2)         key_layer = self.key(hidden_states).view(*hidden_shape).tra...

[View in documentation](modeling_roc_bert.py_docs.md)

### `kv_input_shape`

Occurrences: 3

Context: ...z, tgt_len, -1, self.attention_head_size)         kv_input_shape = (bsz, src_len, -1, self.attention_head_size)   ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `label_inputs`

Occurrences: 3

Context: ...inputs[f"attack_{key}"] = inputs[key]         >>> label_inputs = {}         >>> for key in list(inputs.keys()): ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `labels_attention_mask`

Occurrences: 3

Context: ...ation_ids: Optional[torch.Tensor] = None,         labels_attention_mask: Optional[torch.Tensor] = None,         labels_to...

[View in documentation](modeling_roc_bert.py_docs.md)

### `labels_input_ids`

Occurrences: 7

Context: ...ts_embeds: Optional[torch.Tensor] = None,         labels_input_ids: Optional[torch.Tensor] = None,         labels_in...

[View in documentation](modeling_roc_bert.py_docs.md)

### `labels_input_pronunciation_ids`

Occurrences: 3

Context: ...shape_ids: Optional[torch.Tensor] = None,         labels_input_pronunciation_ids: Optional[torch.Tensor] = None,         labels_at...

[View in documentation](modeling_roc_bert.py_docs.md)

### `labels_input_shape_ids`

Occurrences: 3

Context: ...input_ids: Optional[torch.Tensor] = None,         labels_input_shape_ids: Optional[torch.Tensor] = None,         labels_in...

[View in documentation](modeling_roc_bert.py_docs.md)

### `labels_output`

Occurrences: 2

Context: ...-100] = self.config.pad_token_id                  labels_output = self.roc_bert(                     target_input...

[View in documentation](modeling_roc_bert.py_docs.md)

### `labels_pooled_output`

Occurrences: 2

Context: ...oken_type_ids,                 )                  labels_pooled_output = labels_output[1]                 attack_pooled_...

[View in documentation](modeling_roc_bert.py_docs.md)

### `labels_pooled_output_norm`

Occurrences: 2

Context: ....normalize(pooled_output, dim=-1)                 labels_pooled_output_norm = torch.nn.functional.normalize(labels_pooled_out...

[View in documentation](modeling_roc_bert.py_docs.md)

### `labels_token_type_ids`

Occurrences: 3

Context: ...tion_mask: Optional[torch.Tensor] = None,         labels_token_type_ids: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modeling_roc_bert.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_roc_bert.py_docs.md)

### `layer_idx`

Occurrences: 21

Context: ...:     def __init__(self, config, is_causal=False, layer_idx=None):         super().__init__()         if conf...

[View in documentation](modeling_roc_bert.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...OutputWithPastAndCrossAttentions]:         for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_roc_bert.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_roc_bert.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...ttention_output = cross_attention_output          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_roc_bert.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `loss_fct`

Occurrences: 20

Context: ...     if labels_input_ids is not None:             loss_fct = CrossEntropyLoss()  # -100 index = padding toke...

[View in documentation](modeling_roc_bert.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_roc_bert.py_docs.md)

### `map_inputs_layer`

Occurrences: 4

Context: ...          input_dim += shape_dim             self.map_inputs_layer = torch.nn.Linear(input_dim, config.hidden_size) ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `mask_token_id`

Occurrences: 1

Context: ...mask_token_index = (inputs.input_ids == tokenizer.mask_token_id)[0].nonzero(as_tuple=True)[0]          >>> predic...

[View in documentation](modeling_roc_bert.py_docs.md)

### `mask_token_index`

Occurrences: 2

Context: ...       >>> # retrieve index of {mask}         >>> mask_token_index = (inputs.input_ids == tokenizer.mask_token_id)[0...

[View in documentation](modeling_roc_bert.py_docs.md)

### `masked_lm_loss`

Occurrences: 10

Context: ...o="""     RoCBert Model with contrastive loss and masked_lm_loss during the pretraining.     """ ) class RoCBertFo...

[View in documentation](modeling_roc_bert.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_bidirectional_mask, create_causal_m...

[View in documentation](modeling_roc_bert.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)         self.token_type_embe...

[View in documentation](modeling_roc_bert.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...Overwritten -- `input_pronunciation_ids`          model_inputs = super().prepare_inputs_for_generation(         ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `model_kwargs`

Occurrences: 3

Context: ...ut_pronunciation_ids=None, attention_mask=None, **model_kwargs     ):         input_shape = input_ids.shape     ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `modeling_bert`

Occurrences: 28

Context: ...dding_in   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_roc_bert.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...te_bidirectional_mask, create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_roc_bert.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modeling_roc_bert.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_roc_bert.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_roc_bert.py_docs.md)

### `new_embeddings`

Occurrences: 9

Context: ...ut_embeddings     def set_output_embeddings(self, new_embeddings):         self.cls.predictions.decoder = new_embe...

[View in documentation](modeling_roc_bert.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ..._mask = torch.cat([attention_mask, attention_mask.new_zeros((attention_mask.shape[0], 1))], dim=-1)         d...

[View in documentation](modeling_roc_bert.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...ntions": RoCBertCrossAttention,     }      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_roc_bert.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `num_choices`

Occurrences: 10

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modeling_roc_bert.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...tLayer(config, layer_idx=i) for i in range(config.num_hidden_layers)])      def forward(         self,         hidden...

[View in documentation](modeling_roc_bert.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.config = config ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.pronunciation_embed = nn.Embedding(...

[View in documentation](modeling_roc_bert.py_docs.md)

### `padding_idx`

Occurrences: 3

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.pronunciation_e...

[View in documentation](modeling_roc_bert.py_docs.md)

### `past_key_values`

Occurrences: 51

Context: ...mask: Optional[torch.FloatTensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `past_key_values_length`

Occurrences: 8

Context: ...ion_ids=None,         inputs_embeds=None,         past_key_values_length=0,     ):         if input_ids is not None:      ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `pooled_output`

Occurrences: 16

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_roc_bert.py_docs.md)

### `pooled_output_norm`

Occurrences: 2

Context: ...pooled_output = attack_output[1]                  pooled_output_norm = torch.nn.functional.normalize(pooled_output, di...

[View in documentation](modeling_roc_bert.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             past_key_values=encode...

[View in documentation](modeling_roc_bert.py_docs.md)

### `position_embeddings`

Occurrences: 7

Context: ...ng_idx=config.pad_token_id         )         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_roc_bert.py_docs.md)

### `position_ids`

Occurrences: 44

Context: ...nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_roc_bert.py_docs.md)

### `post_init`

Occurrences: 8

Context: ...e weights and apply final processing         self.post_init()      # Copied from transformers.models.bert.mod...

[View in documentation](modeling_roc_bert.py_docs.md)

### `predicted_token_id`

Occurrences: 2

Context: ...ken_id)[0].nonzero(as_tuple=True)[0]          >>> predicted_token_id = logits[0, mask_token_index].argmax(axis=-1)    ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `prediction_logits`

Occurrences: 1

Context: ...       >>> outputs = model(**inputs)          >>> prediction_logits = outputs.logits         ```         """         ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `prediction_scores`

Occurrences: 8

Context: ...ce_output: torch.Tensor) -> torch.Tensor:         prediction_scores = self.predictions(sequence_output)         retur...

[View in documentation](modeling_roc_bert.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 4

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(         self, input_ids, input_shape_ids=None, i...

[View in documentation](modeling_roc_bert.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_roc_bert.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import apply_...

[View in documentation](modeling_roc_bert.py_docs.md)

### `pronunciation_dim`

Occurrences: 2

Context: ...    if self.enable_pronunciation:                 pronunciation_dim = config.pronunciation_embed_dim                 ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `pronunciation_embed`

Occurrences: 5

Context: ...ze, padding_idx=config.pad_token_id)         self.pronunciation_embed = nn.Embedding(             config.pronunciation_...

[View in documentation](modeling_roc_bert.py_docs.md)

### `pronunciation_embed_dim`

Occurrences: 2

Context: ...          config.pronunciation_vocab_size, config.pronunciation_embed_dim, padding_idx=config.pad_token_id         )       ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `pronunciation_vocab_size`

Occurrences: 1

Context: ...nciation_embed = nn.Embedding(             config.pronunciation_vocab_size, config.pronunciation_embed_dim, padding_idx=conf...

[View in documentation](modeling_roc_bert.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...el from ...processing_utils import Unpack from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_roc_bert.py_docs.md)

### `q_input_shape`

Occurrences: 2

Context: ...src_len = encoder_hidden_states.shape[1]          q_input_shape = (bsz, tgt_len, -1, self.attention_head_size)   ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...del(config, add_pooling_layer=False)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_roc_bert.py_docs.md)

### `query_layer`

Occurrences: 4

Context: ...ention_head_size)          # get all proj         query_layer = self.query(hidden_states).view(*hidden_shape).t...

[View in documentation](modeling_roc_bert.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_roc_bert.py_docs.md)

### `reshaped_logits`

Occurrences: 3

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_roc_bert.py_docs.md)

### `return_dict`

Occurrences: 7

Context: ...         inputs_embeds=inputs_embeds,             return_dict=True,             **kwargs,         )          se...

[View in documentation](modeling_roc_bert.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...zh")          >>> inputs = tokenizer("你好，很高兴认识你", return_tensors="pt")         >>> attack_inputs = {}         >>> ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `roc_bert`

Occurrences: 26

Context: ...ig_class = RoCBertConfig     base_model_prefix = "roc_bert"     supports_gradient_checkpointing = True     _...

[View in documentation](modeling_roc_bert.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...        current_past_key_values = past_key_values.self_attention_cache              # save all key/value_layer to cache ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `self_attention_output`

Occurrences: 3

Context: ...ersKwargs],     ) -> tuple[torch.Tensor]:         self_attention_output, _ = self.attention(             hidden_states,  ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...lf.map_inputs_layer(embedding_in)  # batch_size * seq_len * hidden_dim              token_type_embeddings =...

[View in documentation](modeling_roc_bert.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = RoCBertAttention(con...

[View in documentation](modeling_roc_bert.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ... = inputs_embeds.size()[:-1]          batch_size, seq_length = input_shape          if position_ids is None:  ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `sequence_length`

Occurrences: 33

Context: ...pe_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):             Indices of input sequence tokens ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `sequence_output`

Occurrences: 15

Context: ...rtLMPredictionHead(config)      def forward(self, sequence_output: torch.Tensor) -> torch.Tensor:         predictio...

[View in documentation](modeling_roc_bert.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ... transformers.models.bert.modeling_bert.BertModel.set_input_embeddings     def set_input_embeddings(self, value):       ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `set_output_embeddings`

Occurrences: 6

Context: ...mers.models.bert.modeling_bert.BertForPreTraining.set_output_embeddings     def set_output_embeddings(self, new_embedding...

[View in documentation](modeling_roc_bert.py_docs.md)

### `set_pronunciation_embeddings`

Occurrences: 1

Context: ...turn self.embeddings.pronunciation_embed      def set_pronunciation_embeddings(self, value):         self.embeddings.pronunciati...

[View in documentation](modeling_roc_bert.py_docs.md)

### `set_shape_embeddings`

Occurrences: 1

Context: ...      return self.embeddings.shape_embed      def set_shape_embeddings(self, value):         self.embeddings.shape_embed...

[View in documentation](modeling_roc_bert.py_docs.md)

### `shape_dim`

Occurrences: 2

Context: ...            if self.enable_shape:                 shape_dim = config.shape_embed_dim                 input_di...

[View in documentation](modeling_roc_bert.py_docs.md)

### `shape_embed`

Occurrences: 5

Context: ...ng_idx=config.pad_token_id         )         self.shape_embed = nn.Embedding(             config.shape_vocab_si...

[View in documentation](modeling_roc_bert.py_docs.md)

### `shape_embed_dim`

Occurrences: 2

Context: ...ding(             config.shape_vocab_size, config.shape_embed_dim, padding_idx=config.pad_token_id         )       ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `shape_vocab_size`

Occurrences: 1

Context: ...lf.shape_embed = nn.Embedding(             config.shape_vocab_size, config.shape_embed_dim, padding_idx=config.pad_t...

[View in documentation](modeling_roc_bert.py_docs.md)

### `sim_matrix`

Occurrences: 2

Context: ...ze(attack_pooled_output, dim=-1)                  sim_matrix = torch.matmul(pooled_output_norm, attack_pooled_...

[View in documentation](modeling_roc_bert.py_docs.md)

### `sim_matrix_target`

Occurrences: 2

Context: ...orm.T)  # batch_size * hidden_dim                 sim_matrix_target = torch.matmul(labels_pooled_output_norm, attack_...

[View in documentation](modeling_roc_bert.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_roc_bert.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_roc_bert.py_docs.md)

### `src_len`

Occurrences: 2

Context: ...  bsz, tgt_len = hidden_states.shape[:-1]         src_len = encoder_hidden_states.shape[1]          q_input...

[View in documentation](modeling_roc_bert.py_docs.md)

### `start_logits`

Occurrences: 7

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_roc_bert.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...ts_embeds: Optional[torch.Tensor] = None,         start_positions: Optional[torch.Tensor] = None,         end_posit...

[View in documentation](modeling_roc_bert.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...BertConfig     base_model_prefix = "roc_bert"     supports_gradient_checkpointing = True     _supports_flash_attn = True     _suppo...

[View in documentation](modeling_roc_bert.py_docs.md)

### `target_inputs`

Occurrences: 4

Context: ...device = labels_input_ids.device                  target_inputs = torch.clone(labels_input_ids)                 t...

[View in documentation](modeling_roc_bert.py_docs.md)

### `tgt_len`

Occurrences: 3

Context: ...r]:         # determine input shapes         bsz, tgt_len = hidden_states.shape[:-1]         src_len = enco...

[View in documentation](modeling_roc_bert.py_docs.md)

### `token_type`

Occurrences: 1

Context: ...ngs from word, position, shape, pronunciation and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `token_type_embeddings`

Occurrences: 7

Context: ...tion_embeddings, config.hidden_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_roc_bert.py_docs.md)

### `token_type_ids`

Occurrences: 42

Context: ...     )         self.register_buffer(             "token_type_ids",             torch.zeros(self.position_ids.size(...

[View in documentation](modeling_roc_bert.py_docs.md)

### `torch`

Occurrences: 212

Context: ...llable from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_roc_bert.py_docs.md)

### `torch.nn`

Occurrences: 5

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_roc_bert.py_docs.md)

### `total_loss`

Occurrences: 3

Context: ...     end_logits = end_logits.squeeze(-1)          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers`

Occurrences: 31

Context: ...)             return embedding_in   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertAttention`

Occurrences: 1

Context: ...sor)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertAttention with Bert->RoCBert,BERT->ROC_BERT class RoCBertAt...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertCrossAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.bert.modeling_bert.BertCrossAttention with Bert->RoCBert class RoCBertCrossAttention(nn...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertEncoder`

Occurrences: 1

Context: ...tput)         return layer_output   # Copied from transformers.models.bert.modeling_bert.BertEncoder with Bert->RoCBert class RoCBertEncoder(nn.Module...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertForMaskedLM.__init__`

Occurrences: 1

Context: ...word_embeddings.weight",     }      # Copied from transformers.models.bert.modeling_bert.BertForMaskedLM.__init__ with Bert->RoCBert,bert->roc_bert     def __init_...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertForMaskedLM.get_output_embeddings`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.bert.modeling_bert.BertForMaskedLM.get_output_embeddings     def get_output_embeddings(self):         retu...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertForMaskedLM.set_output_embeddings`

Occurrences: 1

Context: ...n self.cls.predictions.decoder      # Copied from transformers.models.bert.modeling_bert.BertForMaskedLM.set_output_embeddings     def set_output_embeddings(self, new_embedding...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertForMultipleChoice.__init__`

Occurrences: 1

Context: ...Choice(RoCBertPreTrainedModel):     # Copied from transformers.models.bert.modeling_bert.BertForMultipleChoice.__init__ with Bert->RoCBert,bert->roc_bert     def __init_...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertForPreTraining.get_output_embeddings`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.bert.modeling_bert.BertForPreTraining.get_output_embeddings     def get_output_embeddings(self):         retu...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertForPreTraining.set_output_embeddings`

Occurrences: 1

Context: ...n self.cls.predictions.decoder      # Copied from transformers.models.bert.modeling_bert.BertForPreTraining.set_output_embeddings     def set_output_embeddings(self, new_embedding...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertForQuestionAnswering.__init__`

Occurrences: 1

Context: ...wering(RoCBertPreTrainedModel):     # Copied from transformers.models.bert.modeling_bert.BertForQuestionAnswering.__init__ with Bert->RoCBert,bert->roc_bert     def __init_...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertForSequenceClassification.__init__`

Occurrences: 1

Context: ...cation(RoCBertPreTrainedModel):     # Copied from transformers.models.bert.modeling_bert.BertForSequenceClassification.__init__ with Bert->RoCBert,bert->roc_bert     def __init_...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertForTokenClassification.__init__`

Occurrences: 1

Context: ...cation(RoCBertPreTrainedModel):     # Copied from transformers.models.bert.modeling_bert.BertForTokenClassification.__init__ with Bert->RoCBert,bert->roc_bert     def __init_...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...rn attention_output, attn_weights   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->RoCBert class RoCBertIntermediate(nn.M...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertLMHeadModel.__init__`

Occurrences: 1

Context: ...word_embeddings.weight",     }      # Copied from transformers.models.bert.modeling_bert.BertLMHeadModel.__init__ with BertLMHeadModel->RoCBertForCausalLM,Bert->Ro...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertLMHeadModel.get_output_embeddings`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.bert.modeling_bert.BertLMHeadModel.get_output_embeddings     def get_output_embeddings(self):         retu...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertLMHeadModel.set_output_embeddings`

Occurrences: 1

Context: ...n self.cls.predictions.decoder      # Copied from transformers.models.bert.modeling_bert.BertLMHeadModel.set_output_embeddings     def set_output_embeddings(self, new_embedding...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertLMPredictionHead`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertLMPredictionHead with Bert->RoCBert class RoCBertLMPredictionHead(...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertLayer`

Occurrences: 1

Context: ...sor)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertLayer with Bert->RoCBert class RoCBertLayer(GradientChe...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertModel._create_attention_masks`

Occurrences: 1

Context: ...uts.past_key_values,         )      # Copied from transformers.models.bert.modeling_bert.BertModel._create_attention_masks     def _create_attention_masks(         self,   ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertModel.get_input_embeddings`

Occurrences: 1

Context: ...ssing         self.post_init()      # Copied from transformers.models.bert.modeling_bert.BertModel.get_input_embeddings     def get_input_embeddings(self):         retur...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertModel.set_input_embeddings`

Occurrences: 1

Context: ...elf.embeddings.word_embeddings      # Copied from transformers.models.bert.modeling_bert.BertModel.set_input_embeddings     def set_input_embeddings(self, value):       ...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOnlyMLMHead`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOnlyMLMHead with Bert->RoCBert class RoCBertOnlyMLMHead(nn.Mo...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput with Bert->RoCBert class RoCBertOutput(nn.Module)...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPooler`

Occurrences: 1

Context: ...if use_cache else None,         )   # Copied from transformers.models.bert.modeling_bert.BertPooler with Bert->RoCBert class RoCBertPooler(nn.Module)...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPredictionHeadTransform`

Occurrences: 1

Context: ...put)         return pooled_output   # Copied from transformers.models.bert.modeling_bert.BertPredictionHeadTransform with Bert->RoCBert class RoCBertPredictionHeadTra...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.bert.modeling_bert.BertSelfAttention with Bert->RoCBert class RoCBertSelfAttention(nn....

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfOutput`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->RoCBert class RoCBertSelfOutput(nn.Mod...

[View in documentation](modeling_roc_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...)             return embedding_in   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_roc_bert.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.enable_pronunc...

[View in documentation](modeling_roc_bert.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_roc_bert.py_docs.md)

### `use_cache`

Occurrences: 14

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_roc_bert.py_docs.md)

### `value_layer`

Occurrences: 10

Context: ...ates).view(*hidden_shape).transpose(1, 2)         value_layer = self.value(hidden_states).view(*hidden_shape).t...

[View in documentation](modeling_roc_bert.py_docs.md)

### `vocab_size`

Occurrences: 23

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_roc_bert.py_docs.md)

### `word`

Occurrences: 2

Context: ...(nn.Module):     """Construct the embeddings from word, position, shape, pronunciation and token_type em...

[View in documentation](modeling_roc_bert.py_docs.md)

### `word_embeddings`

Occurrences: 8

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_roc_bert.py_docs.md)

