# Keywords: modeling_ernie.py

**File**: `src/transformers/models/ernie/modeling_ernie.py`
**Keywords extracted**: 245

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, E...

[View in documentation](modeling_ernie.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 3

Context: ...ClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_ernie.py_docs.md)

### `AutoTokenizer`

Occurrences: 5

Context: ...   ```python         >>> from transformers import AutoTokenizer, ErnieForPreTraining         >>> import torch    ...

[View in documentation](modeling_ernie.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ... torch import torch.nn as nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_ernie.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions...

[View in documentation](modeling_ernie.py_docs.md)

### `BaseModelOutputWithPoolingAndCrossAttentions`

Occurrences: 4

Context: ...   BaseModelOutputWithPastAndCrossAttentions,     BaseModelOutputWithPoolingAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Maske...

[View in documentation](modeling_ernie.py_docs.md)

### `Cache`

Occurrences: 6

Context: ...ivations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...genera...

[View in documentation](modeling_ernie.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...nse.  import warnings from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_ernie.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 8

Context: ....nn as nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_ernie.py_docs.md)

### `DynamicCache`

Occurrences: 4

Context: ...s import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_ernie.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 4

Context: ...N from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_ernie.py_docs.md)

### `ErnieAttention`

Occurrences: 3

Context: ...nput_tensor)         return hidden_states   class ErnieAttention(nn.Module):     def __init__(self, config, is_cau...

[View in documentation](modeling_ernie.py_docs.md)

### `ErnieConfig`

Occurrences: 2

Context: ...eck_model_inputs from .configuration_ernie import ErnieConfig   logger = logging.get_logger(__name__)   class E...

[View in documentation](modeling_ernie.py_docs.md)

### `ErnieCrossAttention`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class ErnieCrossAttention(nn.Module):     def __init__(self, config, is_cau...

[View in documentation](modeling_ernie.py_docs.md)

### `ErnieEmbeddings`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class ErnieEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_ernie.py_docs.md)

### `ErnieEncoder`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class ErnieEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ernie.py_docs.md)

### `ErnieForCausalLM`

Occurrences: 3

Context: ... head on top for CLM fine-tuning.     """ ) class ErnieForCausalLM(ErniePreTrainedModel, GenerationMixin):     _tied...

[View in documentation](modeling_ernie.py_docs.md)

### `ErnieForMaskedLM`

Occurrences: 4

Context: ...oss_attentions,         )   @auto_docstring class ErnieForMaskedLM(ErniePreTrainedModel):     _tied_weights_keys = {...

[View in documentation](modeling_ernie.py_docs.md)

### `ErnieForMultipleChoice`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class ErnieForMultipleChoice(ErniePreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_ernie.py_docs.md)

### `ErnieForNextSentencePrediction`

Occurrences: 4

Context: ...on (classification)` head on top.     """ ) class ErnieForNextSentencePrediction(ErniePreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_ernie.py_docs.md)

### `ErnieForPreTraining`

Occurrences: 5

Context: ...string(     custom_intro="""     Output type of [`ErnieForPreTraining`].     """ ) class ErnieForPreTrainingOutput(Mode...

[View in documentation](modeling_ernie.py_docs.md)

### `ErnieForPreTrainingOutput`

Occurrences: 3

Context: ... type of [`ErnieForPreTraining`].     """ ) class ErnieForPreTrainingOutput(ModelOutput):     r"""     loss (*optional*, retu...

[View in documentation](modeling_ernie.py_docs.md)

### `ErnieForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class ErnieForQuestionAnswering(ErniePreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_ernie.py_docs.md)

### `ErnieForSequenceClassification`

Occurrences: 2

Context: ...     output) e.g. for GLUE tasks.     """ ) class ErnieForSequenceClassification(ErniePreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_ernie.py_docs.md)

### `ErnieForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class ErnieForTokenClassification(ErniePreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_ernie.py_docs.md)

### `ErnieIntermediate`

Occurrences: 2

Context: ...    return attention_output, attn_weights   class ErnieIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ernie.py_docs.md)

### `ErnieLMPredictionHead`

Occurrences: 4

Context: ...dden_states)         return hidden_states   class ErnieLMPredictionHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ernie.py_docs.md)

### `ErnieLayer`

Occurrences: 4

Context: ...nput_tensor)         return hidden_states   class ErnieLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_ernie.py_docs.md)

### `ErnieModel`

Occurrences: 10

Context: ... as an input to the forward pass.     """ ) class ErnieModel(ErniePreTrainedModel):     _no_split_modules = ["...

[View in documentation](modeling_ernie.py_docs.md)

### `ErnieOnlyMLMHead`

Occurrences: 3

Context: ... attentions=outputs.attentions,         )   class ErnieOnlyMLMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ernie.py_docs.md)

### `ErnieOnlyNSPHead`

Occurrences: 2

Context: ... method.         """         return False   class ErnieOnlyNSPHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ernie.py_docs.md)

### `ErnieOutput`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class ErnieOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ernie.py_docs.md)

### `ErniePooler`

Occurrences: 2

Context: ...ntion_output)         return layer_output   class ErniePooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ernie.py_docs.md)

### `ErniePreTrainedModel`

Occurrences: 11

Context: ...ache else None,         )   @auto_docstring class ErniePreTrainedModel(PreTrainedModel):     config_class = ErnieConfig ...

[View in documentation](modeling_ernie.py_docs.md)

### `ErniePreTrainingHeads`

Occurrences: 2

Context: ...Optional[tuple[torch.FloatTensor]] = None   class ErniePreTrainingHeads(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ernie.py_docs.md)

### `ErniePredictionHeadTransform`

Occurrences: 2

Context: ...oled_output)         return pooled_output   class ErniePredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ernie.py_docs.md)

### `ErnieSelfAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class ErnieSelfAttention(nn.Module):     def __init__(self, config, is_cau...

[View in documentation](modeling_ernie.py_docs.md)

### `ErnieSelfOutput`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class ErnieSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_ernie.py_docs.md)

### `FloatTensor`

Occurrences: 22

Context: ...or] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past_key_values_length: int = 0,...

[View in documentation](modeling_ernie.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...            " `labels` instead.",                 FutureWarning,             )             labels = kwargs.pop("n...

[View in documentation](modeling_ernie.py_docs.md)

### `GenerationMixin`

Occurrences: 3

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...masking_utils import create_bidirectional...

[View in documentation](modeling_ernie.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_ernie.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨 # coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_ernie.py_docs.md)

### `LayerNorm`

Occurrences: 12

Context: ...ype_vocab_size, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_ernie.py_docs.md)

### `LongTensor`

Occurrences: 25

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modeling_ernie.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...rt apply_chunking_to_forward from ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging from...

[View in documentation](modeling_ernie.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([ErnieLayer(config, layer_idx=i) for i in range(c...

[View in documentation](modeling_ernie.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...utputWithCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutput,     NextSentencePredictorOutput,     QuestionAns...

[View in documentation](modeling_ernie.py_docs.md)

### `NextSentencePredictorOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     NextSentencePredictorOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_ernie.py_docs.md)

### `Optional`

Occurrences: 111

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch import torch.nn as nn from t...

[View in documentation](modeling_ernie.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...py...

[View in documentation](modeling_ernie.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_ernie.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...ModelOutput,     NextSentencePredictorOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_ernie.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...ctorOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_ernie.py_docs.md)

### `SoftMax`

Occurrences: 2

Context: ...ing head (scores for each vocabulary token before SoftMax).     seq_relationship_logits (`torch.FloatTensor...

[View in documentation](modeling_ernie.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_ernie.py_docs.md)

### `TransformersKwargs`

Occurrences: 16

Context: ...king_to_forward from ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging from ...utils.generic im...

[View in documentation](modeling_ernie.py_docs.md)

### `Unpack`

Occurrences: 16

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_ernie.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_ernie.py_docs.md)

### `__init__`

Occurrences: 48

Context: ..., position and token_type embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_ernie.py_docs.md)

### `_create_attention_masks`

Occurrences: 2

Context: ...    attention_mask, encoder_attention_mask = self._create_attention_masks(             attention_mask=attention_mask,      ...

[View in documentation](modeling_ernie.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...ossAttention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_ernie.py_docs.md)

### `add_cross_attention`

Occurrences: 5

Context: ... self.is_decoder = config.is_decoder         self.add_cross_attention = config.add_cross_attention         if self.add_...

[View in documentation](modeling_ernie.py_docs.md)

### `add_pooling_layer`

Occurrences: 7

Context: ... = ["ErnieLayer"]      def __init__(self, config, add_pooling_layer=True):         r"""         add_pooling_layer (bo...

[View in documentation](modeling_ernie.py_docs.md)

### `all_head_size`

Occurrences: 8

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_ernie.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ..._utils import Unpack from ...pytorch_utils import apply_chunking_to_forward from ...utils import ModelOutput, TransformersKwa...

[View in documentation](modeling_ernie.py_docs.md)

### `attention_class`

Occurrences: 2

Context: ...f.is_cross_attention = is_cross_attention         attention_class = ErnieCrossAttention if is_cross_attention else ...

[View in documentation](modeling_ernie.py_docs.md)

### `attention_head_size`

Occurrences: 9

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_ernie.py_docs.md)

### `attention_interface`

Occurrences: 6

Context: ...osition": cache_position},             )          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_ernie.py_docs.md)

### `attention_mask`

Occurrences: 70

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_ernie.py_docs.md)

### `attention_output`

Occurrences: 10

Context: ...oss_attention else encoder_attention_mask         attention_output, attn_weights = self.self(             hidden_sta...

[View in documentation](modeling_ernie.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 2

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)          self.is_decoder = config.is_decoder    ...

[View in documentation](modeling_ernie.py_docs.md)

### `attn_output`

Occurrences: 12

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_ernie.py_docs.md)

### `attn_weights`

Occurrences: 15

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_ernie.py_docs.md)

### `auto_docstring`

Occurrences: 21

Context: ... ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging from ...utils.generic import can_return_...

[View in documentation](modeling_ernie.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...TrainedModel):     config_class = ErnieConfig     base_model_prefix = "ernie"     supports_gradient_checkpointing = T...

[View in documentation](modeling_ernie.py_docs.md)

### `batch_size`

Occurrences: 26

Context: ... input_shape = inputs_embeds.size()[:-1]          batch_size, seq_length = input_shape          if position_id...

[View in documentation](modeling_ernie.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 4

Context: ...== effective bsz (input_shape[0])                 buffered_token_type_ids = self.token_type_ids.expand(position_ids.shape[0...

[View in documentation](modeling_ernie.py_docs.md)

### `cache_position`

Occurrences: 25

Context: ... past_key_values: Optional[Cache] = None,         cache_position: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modeling_ernie.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...cache_utils import Cache, DynamicCache, EncoderDecoderCache f...

[View in documentation](modeling_ernie.py_docs.md)

### `can_generate`

Occurrences: 1

Context: ..._mask": attention_mask}      @classmethod     def can_generate(cls) -> bool:         """         Legacy correcti...

[View in documentation](modeling_ernie.py_docs.md)

### `can_return_tuple`

Occurrences: 9

Context: ...o_docstring, logging from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_ernie imp...

[View in documentation](modeling_ernie.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ng from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_ernie import ErnieConfig   lo...

[View in documentation](modeling_ernie.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ...dx=None):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_ernie.py_docs.md)

### `classifier_dropout`

Occurrences: 12

Context: ...          self.ernie = ErnieModel(config)         classifier_dropout = (             config.classifier_dropout if conf...

[View in documentation](modeling_ernie.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...itations under the License.  import warnings from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_ernie.py_docs.md)

### `config_class`

Occurrences: 1

Context: ... class ErniePreTrainedModel(PreTrainedModel):     config_class = ErnieConfig     base_model_prefix = "ernie"    ...

[View in documentation](modeling_ernie.py_docs.md)

### `configuration_ernie`

Occurrences: 1

Context: ...import can_return_tuple, check_model_inputs from .configuration_ernie import ErnieConfig   logger = logging.get_logger(...

[View in documentation](modeling_ernie.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 3

Context: ...port GenerationMixin from ...masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_layers impor...

[View in documentation](modeling_ernie.py_docs.md)

### `create_causal_mask`

Occurrences: 2

Context: .....masking_utils import create_bidirectional_mask, create_causal_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_ernie.py_docs.md)

### `cross_attention_cache`

Occurrences: 3

Context: ...ttentions             key_layer = past_key_values.cross_attention_cache.layers[self.layer_idx].keys             value_lay...

[View in documentation](modeling_ernie.py_docs.md)

### `cross_attention_output`

Occurrences: 2

Context: ...s_attention=True`"                 )              cross_attention_output, _ = self.crossattention(                 self_at...

[View in documentation](modeling_ernie.py_docs.md)

### `cross_attentions`

Occurrences: 4

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             key_layer = past_key_values.cross_att...

[View in documentation](modeling_ernie.py_docs.md)

### `current_past_key_values`

Occurrences: 3

Context: ...ve a simple dynamic cache for example             current_past_key_values = past_key_values             if isinstance(past_...

[View in documentation](modeling_ernie.py_docs.md)

### `custom_intro`

Occurrences: 6

Context: ...  init.zeros_(module.bias)   @auto_docstring(     custom_intro="""     The model can behave as an encoder (with ...

[View in documentation](modeling_ernie.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_ernie.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...arnings from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_ernie.py_docs.md)

### `dummy_token`

Occurrences: 2

Context: ...s((attention_mask.shape[0], 1))], dim=-1)         dummy_token = torch.full(             (effective_batch_size, ...

[View in documentation](modeling_ernie.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opout(embeddings)         return embeddings   def eager_attention_forward(     module: nn.Module,     query: torch.Tensor, ...

[View in documentation](modeling_ernie.py_docs.md)

### `effective_batch_size`

Occurrences: 2

Context: ...s):         input_shape = input_ids.shape         effective_batch_size = input_shape[0]          #  add a dummy token   ...

[View in documentation](modeling_ernie.py_docs.md)

### `embedding_output`

Occurrences: 8

Context: ...lues_length + seq_length, device=device)          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_ernie.py_docs.md)

### `embedding_size`

Occurrences: 2

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_ernie.py_docs.md)

### `encoder_attention_mask`

Occurrences: 24

Context: ...ates: Optional[torch.FloatTensor] = None,         encoder_attention_mask: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_ernie.py_docs.md)

### `encoder_hidden_states`

Occurrences: 29

Context: ...elf,         hidden_states: torch.Tensor,         encoder_hidden_states: Optional[torch.FloatTensor] = None,         atte...

[View in documentation](modeling_ernie.py_docs.md)

### `encoder_outputs`

Occurrences: 3

Context: ...st_key_values=past_key_values,         )          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_ernie.py_docs.md)

### `end_logits`

Occurrences: 6

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_ernie.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_ernie.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...positions: Optional[torch.Tensor] = None,         end_positions: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modeling_ernie.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_ernie.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_ernie.py_docs.md)

### `forward`

Occurrences: 25

Context: ...ask_type_vocab_size, config.hidden_size)      def forward(         self,         input_ids: Optional[torch....

[View in documentation](modeling_ernie.py_docs.md)

### `from`

Occurrences: 23

Context: ...#           This file was automatically generated from src/transformers/models/ernie/modular_ernie.py. #...

[View in documentation](modeling_ernie.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("nghuyong/ernie-1.0-base-zh")         >>> model =...

[View in documentation](modeling_ernie.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_ernie.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ation_ernie import ErnieConfig   logger = logging.get_logger(__name__)   class ErnieEmbeddings(nn.Module):    ...

[View in documentation](modeling_ernie.py_docs.md)

### `get_output_embeddings`

Occurrences: 3

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.cls.predictions.decode...

[View in documentation](modeling_ernie.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...         past_key_values_length = past_key_values.get_seq_length() if past_key_values is not None else 0         i...

[View in documentation](modeling_ernie.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...config)         self.config = config         self.gradient_checkpointing = False          self.embeddings = ErnieEmbedding...

[View in documentation](modeling_ernie.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_ernie.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 6

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is ...

[View in documentation](modeling_ernie.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.attention_head_size)   ...

[View in documentation](modeling_ernie.py_docs.md)

### `hidden_size`

Occurrences: 36

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.po...

[View in documentation](modeling_ernie.py_docs.md)

### `hidden_states`

Occurrences: 75

Context: ...layer_idx      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_ernie.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_ernie.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_ernie.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_ernie.py_docs.md)

### `input_embeds`

Occurrences: 3

Context: ...              config=self.config,                 input_embeds=embedding_output,                 attention_mask=...

[View in documentation](modeling_ernie.py_docs.md)

### `input_ids`

Occurrences: 53

Context: ...den_size)      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         token...

[View in documentation](modeling_ernie.py_docs.md)

### `input_shape`

Occurrences: 14

Context: ...or:         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_ernie.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_ernie.py_docs.md)

### `inputs_embeds`

Occurrences: 45

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         past...

[View in documentation](modeling_ernie.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_ernie.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_ernie.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_ernie.py_docs.md)

### `is_causal`

Occurrences: 11

Context: ...ention(nn.Module):     def __init__(self, config, is_causal=False, layer_idx=None):         super().__init__(...

[View in documentation](modeling_ernie.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ...__(self, config, is_causal=False, layer_idx=None, is_cross_attention=False):         super().__init__()         self.i...

[View in documentation](modeling_ernie.py_docs.md)

### `is_decoder`

Occurrences: 15

Context: ...onfig.attention_probs_dropout_prob)          self.is_decoder = config.is_decoder         self.is_causal = is_c...

[View in documentation](modeling_ernie.py_docs.md)

### `is_encoder_decoder`

Occurrences: 1

Context: ... encoder_hidden_states is not None or self.config.is_encoder_decoder                 else DynamicCache(config=self.con...

[View in documentation](modeling_ernie.py_docs.md)

### `is_updated`

Occurrences: 4

Context: ...es).view(*q_input_shape).transpose(1, 2)          is_updated = past_key_values.is_updated.get(self.layer_idx) ...

[View in documentation](modeling_ernie.py_docs.md)

### `key_layer`

Occurrences: 9

Context: ...ates).view(*hidden_shape).transpose(1, 2)         key_layer = self.key(hidden_states).view(*hidden_shape).tra...

[View in documentation](modeling_ernie.py_docs.md)

### `kv_input_shape`

Occurrences: 3

Context: ...z, tgt_len, -1, self.attention_head_size)         kv_input_shape = (bsz, src_len, -1, self.attention_head_size)   ...

[View in documentation](modeling_ernie.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_ernie.py_docs.md)

### `layer_idx`

Occurrences: 21

Context: ...:     def __init__(self, config, is_causal=False, layer_idx=None):         super().__init__()         if conf...

[View in documentation](modeling_ernie.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...OutputWithPastAndCrossAttentions]:         for i, layer_module in enumerate(self.layer):             hidden_stat...

[View in documentation](modeling_ernie.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_ernie.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...ttention_output = cross_attention_output          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_ernie.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs: ...

[View in documentation](modeling_ernie.py_docs.md)

### `loss_fct`

Occurrences: 21

Context: ... and next_sentence_label is not None:             loss_fct = CrossEntropyLoss()             masked_lm_loss =...

[View in documentation](modeling_ernie.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_ernie.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...        loss_fct = CrossEntropyLoss()             masked_lm_loss = loss_fct(prediction_scores.view(-1, self.config...

[View in documentation](modeling_ernie.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...masking_utils import create_bidirectional_mask, create_causal_m...

[View in documentation](modeling_ernie.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)         self.token_type_embe...

[View in documentation](modeling_ernie.py_docs.md)

### `model_kwargs`

Occurrences: 1

Context: ...eneration(self, input_ids, attention_mask=None, **model_kwargs):         input_shape = input_ids.shape         e...

[View in documentation](modeling_ernie.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...te_bidirectional_mask, create_causal_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_ernie.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modeling_ernie.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_ernie.py_docs.md)

### `modular_ernie`

Occurrences: 2

Context: ...ally generated from src/transformers/models/ernie/modular_ernie.py. #               Do NOT edit this file manuall...

[View in documentation](modeling_ernie.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_ernie.py_docs.md)

### `new_embeddings`

Occurrences: 9

Context: ...ions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictions.decoder = new_embe...

[View in documentation](modeling_ernie.py_docs.md)

### `new_zeros`

Occurrences: 1

Context: ..._mask = torch.cat([attention_mask, attention_mask.new_zeros((attention_mask.shape[0], 1))], dim=-1)         d...

[View in documentation](modeling_ernie.py_docs.md)

### `next_sentence`

Occurrences: 2

Context: ...a restaurant, is presented unsliced."         >>> next_sentence = "The sky is blue due to the shorter wavelength ...

[View in documentation](modeling_ernie.py_docs.md)

### `next_sentence_label`

Occurrences: 7

Context: ...   labels: Optional[torch.Tensor] = None,         next_sentence_label: Optional[torch.Tensor] = None,         **kwargs:...

[View in documentation](modeling_ernie.py_docs.md)

### `next_sentence_loss`

Occurrences: 5

Context: ....config.vocab_size), labels.view(-1))             next_sentence_loss = loss_fct(seq_relationship_score.view(-1, 2), ne...

[View in documentation](modeling_ernie.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...tentions": ErnieCrossAttention,     }      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_ernie.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_ernie.py_docs.md)

### `num_choices`

Occurrences: 9

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modeling_ernie.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...eLayer(config, layer_idx=i) for i in range(config.num_hidden_layers)])      def forward(         self,         hidden...

[View in documentation](modeling_ernie.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.config = config ...

[View in documentation](modeling_ernie.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_ernie.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_ernie.py_docs.md)

### `past_key_values`

Occurrences: 46

Context: ...mask: Optional[torch.FloatTensor] = None,         past_key_values: Optional[Cache] = None,         cache_position: ...

[View in documentation](modeling_ernie.py_docs.md)

### `past_key_values_length`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         past_key_values_length: int = 0,     ) -> torch.Tensor:         if input...

[View in documentation](modeling_ernie.py_docs.md)

### `pooled_output`

Occurrences: 22

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_ernie.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             past_key_values=encode...

[View in documentation](modeling_ernie.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_ernie.py_docs.md)

### `position_ids`

Occurrences: 46

Context: ... nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_ernie.py_docs.md)

### `post_init`

Occurrences: 9

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_ernie.py_docs.md)

### `prediction_logits`

Occurrences: 5

Context: ...nce prediction         (classification) loss.     prediction_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_ernie.py_docs.md)

### `prediction_scores`

Occurrences: 10

Context: ...rd(self, sequence_output, pooled_output):         prediction_scores = self.predictions(sequence_output)         seq_r...

[View in documentation](modeling_ernie.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...attentions=outputs.attentions,         )      def prepare_inputs_for_generation(self, input_ids, attention_mask=None, **model_kwa...

[View in documentation](modeling_ernie.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_ernie.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import apply_...

[View in documentation](modeling_ernie.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...el from ...processing_utils import Unpack from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_ernie.py_docs.md)

### `q_input_shape`

Occurrences: 2

Context: ...src_len = encoder_hidden_states.shape[1]          q_input_shape = (bsz, tgt_len, -1, self.attention_head_size)   ...

[View in documentation](modeling_ernie.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...del(config, add_pooling_layer=False)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_ernie.py_docs.md)

### `query_layer`

Occurrences: 4

Context: ...ention_head_size)          # get all proj         query_layer = self.query(hidden_states).view(*hidden_shape).t...

[View in documentation](modeling_ernie.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_ernie.py_docs.md)

### `reshaped_logits`

Occurrences: 3

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_ernie.py_docs.md)

### `return_dict`

Occurrences: 8

Context: ...         inputs_embeds=inputs_embeds,             return_dict=True,             **kwargs,         )          se...

[View in documentation](modeling_ernie.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...  >>> inputs = tokenizer("Hello, my dog is cute", return_tensors="pt")         >>> outputs = model(**inputs)      ...

[View in documentation](modeling_ernie.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...        current_past_key_values = past_key_values.self_attention_cache              # save all key/value_layer to cache ...

[View in documentation](modeling_ernie.py_docs.md)

### `self_attention_output`

Occurrences: 3

Context: ...ersKwargs],     ) -> tuple[torch.Tensor]:         self_attention_output, _ = self.attention(             hidden_states,  ...

[View in documentation](modeling_ernie.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = ErnieAttention(confi...

[View in documentation](modeling_ernie.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ... = inputs_embeds.size()[:-1]          batch_size, seq_length = input_shape          if position_ids is None:  ...

[View in documentation](modeling_ernie.py_docs.md)

### `seq_relationship`

Occurrences: 4

Context: ...ions = ErnieLMPredictionHead(config)         self.seq_relationship = nn.Linear(config.hidden_size, 2)      def forwa...

[View in documentation](modeling_ernie.py_docs.md)

### `seq_relationship_logits`

Occurrences: 5

Context: ...es for each vocabulary token before SoftMax).     seq_relationship_logits (`torch.FloatTensor` of shape `(batch_size, 2)`):...

[View in documentation](modeling_ernie.py_docs.md)

### `seq_relationship_score`

Occurrences: 7

Context: ...cores = self.predictions(sequence_output)         seq_relationship_score = self.seq_relationship(pooled_output)         re...

[View in documentation](modeling_ernie.py_docs.md)

### `seq_relationship_scores`

Occurrences: 3

Context: ...   )          pooled_output = outputs[1]          seq_relationship_scores = self.cls(pooled_output)          next_sentence_...

[View in documentation](modeling_ernie.py_docs.md)

### `sequence_length`

Occurrences: 18

Context: ...pe_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Task type embedding i...

[View in documentation](modeling_ernie.py_docs.md)

### `sequence_output`

Occurrences: 17

Context: ...tion_ids,             **kwargs,         )         sequence_output = encoder_outputs[0]         pooled_output = self...

[View in documentation](modeling_ernie.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_ernie.py_docs.md)

### `set_output_embeddings`

Occurrences: 3

Context: ...     return self.cls.predictions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictio...

[View in documentation](modeling_ernie.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_ernie.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_ernie.py_docs.md)

### `src_len`

Occurrences: 2

Context: ...  bsz, tgt_len = hidden_states.shape[:-1]         src_len = encoder_hidden_states.shape[1]          q_input...

[View in documentation](modeling_ernie.py_docs.md)

### `start_logits`

Occurrences: 7

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_ernie.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_ernie.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...ts_embeds: Optional[torch.Tensor] = None,         start_positions: Optional[torch.Tensor] = None,         end_posit...

[View in documentation](modeling_ernie.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...= ErnieConfig     base_model_prefix = "ernie"     supports_gradient_checkpointing = True     _supports_flash_attn = True     _suppo...

[View in documentation](modeling_ernie.py_docs.md)

### `task_type_embeddings`

Occurrences: 4

Context: ...d         if config.use_task_id:             self.task_type_embeddings = nn.Embedding(config.task_type_vocab_size, confi...

[View in documentation](modeling_ernie.py_docs.md)

### `task_type_id`

Occurrences: 19

Context: ... embeddings + position_embeddings          # add `task_type_id` for ERNIE model         if self.use_task_id:    ...

[View in documentation](modeling_ernie.py_docs.md)

### `task_type_ids`

Occurrences: 40

Context: ...e_ids: Optional[torch.LongTensor] = None,         task_type_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_ernie.py_docs.md)

### `task_type_vocab_size`

Occurrences: 10

Context: ...  self.task_type_embeddings = nn.Embedding(config.task_type_vocab_size, config.hidden_size)      def forward(         se...

[View in documentation](modeling_ernie.py_docs.md)

### `tgt_len`

Occurrences: 3

Context: ...r]:         # determine input shapes         bsz, tgt_len = hidden_states.shape[:-1]         src_len = enco...

[View in documentation](modeling_ernie.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_ernie.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...tion_embeddings, config.hidden_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_ernie.py_docs.md)

### `token_type_ids`

Occurrences: 42

Context: ...     )         self.register_buffer(             "token_type_ids", torch.zeros(self.position_ids.size(), dtype=tor...

[View in documentation](modeling_ernie.py_docs.md)

### `torch`

Occurrences: 187

Context: ...aclass from typing import Optional, Union  import torch import torch.nn as nn from torch.nn import BCEWit...

[View in documentation](modeling_ernie.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...yping import Optional, Union  import torch import torch.nn as nn from torch.nn import BCEWithLogitsLoss, Cro...

[View in documentation](modeling_ernie.py_docs.md)

### `total_loss`

Occurrences: 6

Context: ...self.cls(sequence_output, pooled_output)          total_loss = None         if labels is not None and next_sen...

[View in documentation](modeling_ernie.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_ernie.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...   This file was automatically generated from src/transformers/models/ernie/modular_ernie.py. #               Do...

[View in documentation](modeling_ernie.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_ernie.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch import torch...

[View in documentation](modeling_ernie.py_docs.md)

### `use_cache`

Occurrences: 19

Context: ... past_key_values: Optional[Cache] = None,         use_cache: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_ernie.py_docs.md)

### `use_task_id`

Occurrences: 4

Context: ...h.long), persistent=False         )          self.use_task_id = config.use_task_id         if config.use_task_i...

[View in documentation](modeling_ernie.py_docs.md)

### `value_layer`

Occurrences: 10

Context: ...ates).view(*hidden_shape).transpose(1, 2)         value_layer = self.value(hidden_states).view(*hidden_shape).t...

[View in documentation](modeling_ernie.py_docs.md)

### `vocab_size`

Occurrences: 14

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_ernie.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_ernie.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache=True` is incompa...

[View in documentation](modeling_ernie.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...ions and # limitations under the License.  import warnings from collections.abc import Callable from datacla...

[View in documentation](modeling_ernie.py_docs.md)

### `word`

Occurrences: 11

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_ernie.py_docs.md)

### `word_embeddings`

Occurrences: 7

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_ernie.py_docs.md)

