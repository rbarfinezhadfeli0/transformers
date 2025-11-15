# Keywords: modeling_convbert.py

**File**: `src/transformers/models/convbert/modeling_convbert.py`
**Keywords extracted**: 218

---

## Keyword Index

### `ACT2FN`

Occurrences: 4

Context: ...initialization as init from ...activations import ACT2FN, get_activation from ...modeling_layers import Gr...

[View in documentation](modeling_convbert.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ...tr(self, "crossattention"):                 raise AttributeError(                     f"If `encoder_hidden_states`...

[View in documentation](modeling_convbert.py_docs.md)

### `AutoTokenizer`

Occurrences: 1

Context: ...ary.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_convbert.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_convbert.py_docs.md)

### `BaseModelOutputWithCrossAttentions`

Occurrences: 4

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutpu...

[View in documentation](modeling_convbert.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...odel."""  import math from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_convbert.py_docs.md)

### `ConvBert`

Occurrences: 1

Context: ...els.xlm.modeling_xlm.XLMSequenceSummary with XLM->ConvBert class ConvBertSequenceSummary(nn.Module):     r""...

[View in documentation](modeling_convbert.py_docs.md)

### `ConvBertAttention`

Occurrences: 3

Context: ...nput_tensor)         return hidden_states   class ConvBertAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_convbert.py_docs.md)

### `ConvBertClassificationHead`

Occurrences: 2

Context: ...rator_hidden_states.attentions,         )   class ConvBertClassificationHead(nn.Module):     """Head for sentence-level classi...

[View in documentation](modeling_convbert.py_docs.md)

### `ConvBertConfig`

Occurrences: 4

Context: ...   logging, ) from .configuration_convbert import ConvBertConfig   logger = logging.get_logger(__name__)   class C...

[View in documentation](modeling_convbert.py_docs.md)

### `ConvBertEmbeddings`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class ConvBertEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_convbert.py_docs.md)

### `ConvBertEncoder`

Occurrences: 2

Context: ...ntion_output)         return layer_output   class ConvBertEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_convbert.py_docs.md)

### `ConvBertForMaskedLM`

Occurrences: 2

Context: ...     return hidden_states   @auto_docstring class ConvBertForMaskedLM(ConvBertPreTrainedModel):     _tied_weights_keys ...

[View in documentation](modeling_convbert.py_docs.md)

### `ConvBertForMultipleChoice`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class ConvBertForMultipleChoice(ConvBertPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_convbert.py_docs.md)

### `ConvBertForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class ConvBertForQuestionAnswering(ConvBertPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_convbert.py_docs.md)

### `ConvBertForSequenceClassification`

Occurrences: 2

Context: ...oled output) e.g. for GLUE tasks.     """ ) class ConvBertForSequenceClassification(ConvBertPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_convbert.py_docs.md)

### `ConvBertForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class ConvBertForTokenClassification(ConvBertPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_convbert.py_docs.md)

### `ConvBertGeneratorPredictions`

Occurrences: 2

Context: ...,         )          return hidden_states   class ConvBertGeneratorPredictions(nn.Module):     """Prediction module for the gene...

[View in documentation](modeling_convbert.py_docs.md)

### `ConvBertIntermediate`

Occurrences: 2

Context: ...       x = x + self.bias         return x   class ConvBertIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_convbert.py_docs.md)

### `ConvBertLayer`

Occurrences: 3

Context: ...nput_tensor)         return hidden_states   class ConvBertLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_convbert.py_docs.md)

### `ConvBertModel`

Occurrences: 8

Context: ... attention mask is (precomputed for all layers in ConvBertModel forward() function)             attention_scores ...

[View in documentation](modeling_convbert.py_docs.md)

### `ConvBertOutput`

Occurrences: 2

Context: ...dden_states)         return hidden_states   class ConvBertOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_convbert.py_docs.md)

### `ConvBertPreTrainedModel`

Occurrences: 8

Context: ...        return embeddings   @auto_docstring class ConvBertPreTrainedModel(PreTrainedModel):     config: ConvBertConfig     ...

[View in documentation](modeling_convbert.py_docs.md)

### `ConvBertPredictionHeadTransform`

Occurrences: 1

Context: ...ttentions=all_cross_attentions,         )   class ConvBertPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_convbert.py_docs.md)

### `ConvBertSelfAttention`

Occurrences: 2

Context: ...)         x += self.bias         return x   class ConvBertSelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_convbert.py_docs.md)

### `ConvBertSelfOutput`

Occurrences: 2

Context: ...e (context_layer,)         return outputs   class ConvBertSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_convbert.py_docs.md)

### `ConvBertSequenceSummary`

Occurrences: 2

Context: ...g_xlm.XLMSequenceSummary with XLM->ConvBert class ConvBertSequenceSummary(nn.Module):     r"""     Compute a single vector ...

[View in documentation](modeling_convbert.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 6

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_convbert.py_docs.md)

### `FloatTensor`

Occurrences: 26

Context: ...or] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,     ) -> torch.LongTensor:         if in...

[View in documentation](modeling_convbert.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...FN, get_activation from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_convbert.py_docs.md)

### `GroupedLinearLayer`

Occurrences: 4

Context: ...ros_(module.bias)         elif isinstance(module, GroupedLinearLayer):             init.normal_(module.weight, mean=0....

[View in documentation](modeling_convbert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_convbert.py_docs.md)

### `LayerNorm`

Occurrences: 15

Context: ..._vocab_size, config.embedding_size)          self.LayerNorm = nn.LayerNorm(config.embedding_size, eps=config....

[View in documentation](modeling_convbert.py_docs.md)

### `LongTensor`

Occurrences: 37

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modeling_convbert.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([ConvBertLayer(config) for _ in range(config.num_...

[View in documentation](modeling_convbert.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...utputWithCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_convbert.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...ntion module of PyTorch >=1.1.0             raise NotImplementedError          self.summary = nn.Identity()         if ...

[View in documentation](modeling_convbert.py_docs.md)

### `Optional`

Occurrences: 82

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_convbert.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_convbert.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_convbert.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...rmissions and # limitations under the License. """PyTorch ConvBERT model."""  import math from collections....

[View in documentation](modeling_convbert.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_convbert.py_docs.md)

### `SeparableConv1D`

Occurrences: 3

Context: ...nit_weights(module)         if isinstance(module, SeparableConv1D):             init.zeros_(module.bias)         el...

[View in documentation](modeling_convbert.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_convbert.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_convbert.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...    if not self.is_decoder:                 raise TypeError(f"{self} should be used as a decoder model if cro...

[View in documentation](modeling_convbert.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_convbert.py_docs.md)

### `__init__`

Occurrences: 40

Context: ..., position and token_type embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_convbert.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_convbert.py_docs.md)

### `activation_string`

Occurrences: 3

Context: ....Linear(config.hidden_size, num_classes)          activation_string = getattr(config, "summary_activation", None)    ...

[View in documentation](modeling_convbert.py_docs.md)

### `add_cross_attention`

Occurrences: 6

Context: ... self.is_decoder = config.is_decoder         self.add_cross_attention = config.add_cross_attention         if self.add_...

[View in documentation](modeling_convbert.py_docs.md)

### `all_cross_attentions`

Occurrences: 5

Context: ...tions = () if output_attentions else None         all_cross_attentions = () if output_attentions and self.config.add_cro...

[View in documentation](modeling_convbert.py_docs.md)

### `all_head_size`

Occurrences: 10

Context: ...ze // self.num_attention_heads) // 2         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_convbert.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...ple, BaseModelOutputWithCrossAttentions]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_convbert.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None         all_c...

[View in documentation](modeling_convbert.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import (     auto_docstring,     lo...

[View in documentation](modeling_convbert.py_docs.md)

### `attention_head_size`

Occurrences: 9

Context: ... divisible by num_attention_heads")          self.attention_head_size = (config.hidden_size // self.num_attention_heads...

[View in documentation](modeling_convbert.py_docs.md)

### `attention_mask`

Occurrences: 33

Context: ...elf,         hidden_states: torch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         enco...

[View in documentation](modeling_convbert.py_docs.md)

### `attention_output`

Occurrences: 9

Context: ...             output_attentions,         )         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_convbert.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_convbert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...      )          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)      def forward(         self,         hidden_s...

[View in documentation](modeling_convbert.py_docs.md)

### `attention_scores`

Occurrences: 6

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_convbert.py_docs.md)

### `auto_docstring`

Occurrences: 14

Context: ...ly_chunking_to_forward from ...utils import (     auto_docstring,     logging, ) from .configuration_convbert impo...

[View in documentation](modeling_convbert.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...(PreTrainedModel):     config: ConvBertConfig     base_model_prefix = "convbert"     supports_gradient_checkpointing ...

[View in documentation](modeling_convbert.py_docs.md)

### `batch_size`

Occurrences: 22

Context: ...le[torch.Tensor, Optional[torch.Tensor]]:         batch_size, seq_length, _ = hidden_states.shape         # If...

[View in documentation](modeling_convbert.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 4

Context: ... hasattr(self, "token_type_ids"):                 buffered_token_type_ids = self.token_type_ids[:, :seq_length]            ...

[View in documentation](modeling_convbert.py_docs.md)

### `buffered_token_type_ids_expanded`

Occurrences: 4

Context: ...lf.token_type_ids[:, :seq_length]                 buffered_token_type_ids_expanded = buffered_token_type_ids.expand(input_shape[0], ...

[View in documentation](modeling_convbert.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ... config):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_convbert.py_docs.md)

### `classifier_dropout`

Occurrences: 8

Context: ...r(config.hidden_size, config.hidden_size)         classifier_dropout = (             config.classifier_dropout if conf...

[View in documentation](modeling_convbert.py_docs.md)

### `cls_index`

Occurrences: 14

Context: ...n of all tokens hidden states                 - `"cls_index"` -- Supply a Tensor of classification token posi...

[View in documentation](modeling_convbert.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: .... """PyTorch ConvBERT model."""  import math from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_convbert.py_docs.md)

### `configuration_convbert`

Occurrences: 1

Context: ...import (     auto_docstring,     logging, ) from .configuration_convbert import ConvBertConfig   logger = logging.get_logg...

[View in documentation](modeling_convbert.py_docs.md)

### `context_layer`

Occurrences: 10

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_convbert.py_docs.md)

### `conv_attn_layer`

Occurrences: 2

Context: ...ntion_head_size         ).transpose(1, 2)         conv_attn_layer = torch.multiply(mixed_key_conv_attn_layer, mixed...

[View in documentation](modeling_convbert.py_docs.md)

### `conv_kernel_layer`

Occurrences: 8

Context: ...ize, self.conv_kernel_size         )         self.conv_kernel_layer = nn.Linear(self.all_head_size, self.num_attentio...

[View in documentation](modeling_convbert.py_docs.md)

### `conv_kernel_size`

Occurrences: 11

Context: ...self.head_ratio = config.head_ratio          self.conv_kernel_size = config.conv_kernel_size         if config.hidde...

[View in documentation](modeling_convbert.py_docs.md)

### `conv_out`

Occurrences: 2

Context: ...t_layer.permute(0, 2, 1, 3).contiguous()          conv_out = torch.reshape(conv_out_layer, [batch_size, -1, ...

[View in documentation](modeling_convbert.py_docs.md)

### `conv_out_layer`

Occurrences: 18

Context: ...ntion_heads * self.conv_kernel_size)         self.conv_out_layer = nn.Linear(config.hidden_size, self.all_head_siz...

[View in documentation](modeling_convbert.py_docs.md)

### `cross_attention_outputs`

Occurrences: 3

Context: ...ss_attention=True`"                 )             cross_attention_outputs = self.crossattention(                 attention_...

[View in documentation](modeling_convbert.py_docs.md)

### `cross_attentions`

Occurrences: 1

Context: ...      attentions=all_self_attentions,             cross_attentions=all_cross_attentions,         )   class ConvBertP...

[View in documentation](modeling_convbert.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...t_proj(x)         return x   @auto_docstring(     custom_intro="""     ConvBERT Model transformer with a sequenc...

[View in documentation](modeling_convbert.py_docs.md)

### `embedding_size`

Occurrences: 10

Context: ...beddings = nn.Embedding(config.vocab_size, config.embedding_size, padding_idx=config.pad_token_id)         self.po...

[View in documentation](modeling_convbert.py_docs.md)

### `embeddings_project`

Occurrences: 3

Context: ...ding_size != config.hidden_size:             self.embeddings_project = nn.Linear(config.embedding_size, config.hidden_...

[View in documentation](modeling_convbert.py_docs.md)

### `encoder_attention_mask`

Occurrences: 4

Context: ...en_states: Optional[torch.Tensor] = None,         encoder_attention_mask: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_convbert.py_docs.md)

### `encoder_hidden_states`

Occurrences: 12

Context: ...mask: Optional[torch.FloatTensor] = None,         encoder_hidden_states: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_convbert.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_convbert.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_convbert.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_convbert.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ..._shape, dtype=torch.long, device=device)          extended_attention_mask = self.get_extended_attention_mask(attention_mask...

[View in documentation](modeling_convbert.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_convbert.py_docs.md)

### `first_dropout`

Occurrences: 3

Context: ...ctivation_string else nn.Identity()          self.first_dropout = nn.Identity()         if hasattr(config, "summa...

[View in documentation](modeling_convbert.py_docs.md)

### `forward`

Occurrences: 21

Context: ...=torch.long), persistent=False         )      def forward(         self,         input_ids: Optional[torch....

[View in documentation](modeling_convbert.py_docs.md)

### `full_like`

Occurrences: 1

Context: ..._index is None:                 cls_index = torch.full_like(                     hidden_states[..., :1, :],  ...

[View in documentation](modeling_convbert.py_docs.md)

### `generator_hidden_states`

Occurrences: 7

Context: ...ze, config.embedding_size)      def forward(self, generator_hidden_states: torch.FloatTensor) -> torch.FloatTensor:        ...

[View in documentation](modeling_convbert.py_docs.md)

### `generator_lm_head`

Occurrences: 5

Context: ...vBertPreTrainedModel):     _tied_weights_keys = {"generator_lm_head.weight": "convbert.embeddings.word_embeddings.wei...

[View in documentation](modeling_convbert.py_docs.md)

### `generator_predictions`

Occurrences: 2

Context: ...elf.convbert = ConvBertModel(config)         self.generator_predictions = ConvBertGeneratorPredictions(config)          s...

[View in documentation](modeling_convbert.py_docs.md)

### `generator_sequence_output`

Occurrences: 2

Context: ...tates,             return_dict,         )         generator_sequence_output = generator_hidden_states[0]          prediction_...

[View in documentation](modeling_convbert.py_docs.md)

### `get_activation`

Occurrences: 3

Context: ...zation as init from ...activations import ACT2FN, get_activation from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_convbert.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...e=device)          extended_attention_mask = self.get_extended_attention_mask(attention_mask, input_shape)          hidden_stat...

[View in documentation](modeling_convbert.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_convbert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...convbert import ConvBertConfig   logger = logging.get_logger(__name__)   class ConvBertEmbeddings(nn.Module): ...

[View in documentation](modeling_convbert.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.generator_lm_head     ...

[View in documentation](modeling_convbert.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_convbert.py_docs.md)

### `group_in_dim`

Occurrences: 3

Context: ...        self.num_groups = num_groups         self.group_in_dim = self.input_size // self.num_groups         self...

[View in documentation](modeling_convbert.py_docs.md)

### `group_out_dim`

Occurrences: 2

Context: ...= self.input_size // self.num_groups         self.group_out_dim = self.output_size // self.num_groups         sel...

[View in documentation](modeling_convbert.py_docs.md)

### `head_ratio`

Occurrences: 4

Context: ...tion_heads = config.num_attention_heads // config.head_ratio         if new_num_attention_heads < 1:          ...

[View in documentation](modeling_convbert.py_docs.md)

### `hidden_act`

Occurrences: 7

Context: ...groups             )         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_convbert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is ...

[View in documentation](modeling_convbert.py_docs.md)

### `hidden_size`

Occurrences: 37

Context: ...ig):         super().__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr...

[View in documentation](modeling_convbert.py_docs.md)

### `hidden_states`

Occurrences: 90

Context: ...=config.initializer_range)      def forward(self, hidden_states: torch.Tensor) -> torch.Tensor:         x = self....

[View in documentation](modeling_convbert.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_convbert.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_convbert.py_docs.md)

### `implements`

Occurrences: 1

Context: ...ass SeparableConv1D(nn.Module):     """This class implements separable convolution, i.e. a depthwise and a poi...

[View in documentation](modeling_convbert.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN, get_ac...

[View in documentation](modeling_convbert.py_docs.md)

### `initializer_range`

Occurrences: 3

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)             init.zeros_(module.bias)   class Sep...

[View in documentation](modeling_convbert.py_docs.md)

### `input_filters`

Occurrences: 5

Context: ...ointwise layer"""      def __init__(self, config, input_filters, output_filters, kernel_size, **kwargs):         ...

[View in documentation](modeling_convbert.py_docs.md)

### `input_ids`

Occurrences: 36

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         token...

[View in documentation](modeling_convbert.py_docs.md)

### `input_shape`

Occurrences: 11

Context: ...or:         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_convbert.py_docs.md)

### `input_size`

Occurrences: 6

Context: ...pedLinearLayer(nn.Module):     def __init__(self, input_size, output_size, num_groups):         super().__init...

[View in documentation](modeling_convbert.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_convbert.py_docs.md)

### `inputs_embeds`

Occurrences: 35

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,     ) -> tor...

[View in documentation](modeling_convbert.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_convbert.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_convbert.py_docs.md)

### `intermediate_size`

Occurrences: 4

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         else:             self.dense = GroupedLi...

[View in documentation](modeling_convbert.py_docs.md)

### `is_decoder`

Occurrences: 4

Context: ...ttention = ConvBertAttention(config)         self.is_decoder = config.is_decoder         self.add_cross_attent...

[View in documentation](modeling_convbert.py_docs.md)

### `kernel_size`

Occurrences: 7

Context: ...it__(self, config, input_filters, output_filters, kernel_size, **kwargs):         super().__init__()         se...

[View in documentation](modeling_convbert.py_docs.md)

### `key_conv_attn_layer`

Occurrences: 2

Context: ...ig.hidden_size, self.all_head_size)          self.key_conv_attn_layer = SeparableConv1D(             config, config.hid...

[View in documentation](modeling_convbert.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...ntion_head_size         ).transpose(1, 2)         key_layer = mixed_key_layer.view(batch_size, -1, self.num_a...

[View in documentation](modeling_convbert.py_docs.md)

### `last_dropout`

Occurrences: 3

Context: ...opout(config.summary_first_dropout)          self.last_dropout = nn.Identity()         if hasattr(config, "summa...

[View in documentation](modeling_convbert.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...n BaseModelOutputWithCrossAttentions(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_convbert.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...nfig.add_cross_attention else None         for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_convbert.py_docs.md)

### `layer_norm_eps`

Occurrences: 5

Context: ... = nn.LayerNorm(config.embedding_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_convbert.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...ttentions if we output attention weights          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_convbert.py_docs.md)

### `layer_outputs`

Occurrences: 4

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states,   ...

[View in documentation](modeling_convbert.py_docs.md)

### `loss_fct`

Occurrences: 16

Context: ... layer         if labels is not None:             loss_fct = nn.CrossEntropyLoss()  # -100 index = padding t...

[View in documentation](modeling_convbert.py_docs.md)

### `math`

Occurrences: 2

Context: ...he License. """PyTorch ConvBERT model."""  import math from collections.abc import Callable from typing ...

[View in documentation](modeling_convbert.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.embedding_size)         self.token_type_e...

[View in documentation](modeling_convbert.py_docs.md)

### `mixed_key_conv_attn_layer`

Occurrences: 4

Context: ..._value_layer = self.value(hidden_states)          mixed_key_conv_attn_layer = self.key_conv_attn_layer(hidden_states.transpos...

[View in documentation](modeling_convbert.py_docs.md)

### `mixed_key_layer`

Occurrences: 3

Context: ...if encoder_hidden_states is not None:             mixed_key_layer = self.key(encoder_hidden_states)             mix...

[View in documentation](modeling_convbert.py_docs.md)

### `mixed_query_layer`

Occurrences: 3

Context: ...ixed_key_conv_attn_layer.transpose(1, 2)          mixed_query_layer = self.query(hidden_states)         query_layer =...

[View in documentation](modeling_convbert.py_docs.md)

### `mixed_value_layer`

Occurrences: 3

Context: ...yer = self.key(encoder_hidden_states)             mixed_value_layer = self.value(encoder_hidden_states)         else:...

[View in documentation](modeling_convbert.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...activations import ACT2FN, get_activation from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_convbert.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithCrossAttentions, ...

[View in documentation](modeling_convbert.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_convbert.py_docs.md)

### `modeling_xlm`

Occurrences: 1

Context: ...en_states   # Copied from transformers.models.xlm.modeling_xlm.XLMSequenceSummary with XLM->ConvBert class ConvB...

[View in documentation](modeling_convbert.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_convbert.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...conv_out], 2)          # conv and context         new_context_layer_shape = context_layer.size()[:-2] + (             self....

[View in documentation](modeling_convbert.py_docs.md)

### `new_num_attention_heads`

Occurrences: 3

Context: ...fig.num_attention_heads})"             )          new_num_attention_heads = config.num_attention_heads // config.head_ratio...

[View in documentation](modeling_convbert.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_convbert.py_docs.md)

### `num_attention_heads`

Occurrences: 16

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_convbert.py_docs.md)

### `num_choices`

Occurrences: 8

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modeling_convbert.py_docs.md)

### `num_classes`

Occurrences: 3

Context: ...labels and config.num_labels > 0:                 num_classes = config.num_labels             else:            ...

[View in documentation](modeling_convbert.py_docs.md)

### `num_groups`

Occurrences: 13

Context: ...:     def __init__(self, input_size, output_size, num_groups):         super().__init__()         self.input_s...

[View in documentation](modeling_convbert.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...List([ConvBertLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_convbert.py_docs.md)

### `num_labels`

Occurrences: 21

Context: ...) -- If `True`, the projection outputs to `config.num_labels` classes               (otherwise to `config.hidd...

[View in documentation](modeling_convbert.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...out = nn.Dropout(classifier_dropout)         self.out_proj = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_convbert.py_docs.md)

### `output_attentions`

Occurrences: 34

Context: ...en_states: Optional[torch.Tensor] = None,         output_attentions: Optional[bool] = False,     ) -> tuple[torch.Ten...

[View in documentation](modeling_convbert.py_docs.md)

### `output_filters`

Occurrences: 3

Context: ...""      def __init__(self, config, input_filters, output_filters, kernel_size, **kwargs):         super().__init__...

[View in documentation](modeling_convbert.py_docs.md)

### `output_hidden_states`

Occurrences: 25

Context: ...utput_attentions: Optional[bool] = False,         output_hidden_states: Optional[bool] = False,         return_dict: Opt...

[View in documentation](modeling_convbert.py_docs.md)

### `output_size`

Occurrences: 8

Context: ...er(nn.Module):     def __init__(self, input_size, output_size, num_groups):         super().__init__()         ...

[View in documentation](modeling_convbert.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...b_size, config.embedding_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_convbert.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ...bedding(config.vocab_size, config.embedding_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_convbert.py_docs.md)

### `pooled_output`

Occurrences: 2

Context: ... )          sequence_output = outputs[0]          pooled_output = self.sequence_summary(sequence_output)         ...

[View in documentation](modeling_convbert.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_convbert.py_docs.md)

### `position_ids`

Occurrences: 31

Context: ... nn.Dropout(config.hidden_dropout_prob)         # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_convbert.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_convbert.py_docs.md)

### `prediction_scores`

Occurrences: 6

Context: ...ence_output = generator_hidden_states[0]          prediction_scores = self.generator_predictions(generator_sequence_o...

[View in documentation](modeling_convbert.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_convbert.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_convbert.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...elf.convbert = ConvBertModel(config)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_convbert.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...d_query_layer = self.query(hidden_states)         query_layer = mixed_query_layer.view(             batch_size,...

[View in documentation](modeling_convbert.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_convbert.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_convbert.py_docs.md)

### `return_dict`

Occurrences: 42

Context: ...ut_hidden_states: Optional[bool] = False,         return_dict: Optional[bool] = True,     ) -> Union[tuple, Bas...

[View in documentation](modeling_convbert.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...rch.Tensor, Optional[torch.FloatTensor]]:         self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_convbert.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...rch.Tensor, Optional[torch.FloatTensor]]:         self_outputs = self.self(             hidden_states,          ...

[View in documentation](modeling_convbert.py_docs.md)

### `seq_len`

Occurrences: 1

Context: ...tates (`torch.FloatTensor` of shape `[batch_size, seq_len, hidden_size]`):                 The hidden state...

[View in documentation](modeling_convbert.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = ConvBertAttention(co...

[View in documentation](modeling_convbert.py_docs.md)

### `seq_length`

Occurrences: 8

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_convbert.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modeling_convbert.py_docs.md)

### `sequence_output`

Occurrences: 10

Context: ...      return_dict=return_dict,         )          sequence_output = outputs[0]         logits = self.classifier(seq...

[View in documentation](modeling_convbert.py_docs.md)

### `sequence_summary`

Occurrences: 2

Context: ...elf.convbert = ConvBertModel(config)         self.sequence_summary = ConvBertSequenceSummary(config)         self.cl...

[View in documentation](modeling_convbert.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_convbert.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...):         return self.generator_lm_head      def set_output_embeddings(self, word_embeddings):         self.generator_lm...

[View in documentation](modeling_convbert.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_convbert.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_convbert.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_convbert.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_convbert.py_docs.md)

### `summary_activation`

Occurrences: 2

Context: ...herwise to `config.hidden_size`).             - **summary_activation** (`Optional[str]`) -- Set to `"tanh"` to add a t...

[View in documentation](modeling_convbert.py_docs.md)

### `summary_first_dropout`

Occurrences: 4

Context: ...or `None` will add no activation.             - **summary_first_dropout** (`float`) -- Optional dropout probability befor...

[View in documentation](modeling_convbert.py_docs.md)

### `summary_last_dropout`

Occurrences: 4

Context: ...re the projection and activation.             - **summary_last_dropout** (`float`)-- Optional dropout probability after ...

[View in documentation](modeling_convbert.py_docs.md)

### `summary_proj_to_labels`

Occurrences: 3

Context: ...tion after the vector extraction.             - **summary_proj_to_labels** (`bool`) -- If `True`, the projection outputs t...

[View in documentation](modeling_convbert.py_docs.md)

### `summary_type`

Occurrences: 10

Context: ...for the default values it uses):              - **summary_type** (`str`) -- The method to use to make this summa...

[View in documentation](modeling_convbert.py_docs.md)

### `summary_use_proj`

Occurrences: 3

Context: ...ed now, use multi-head attention              - **summary_use_proj** (`bool`) -- Add a projection after the vector e...

[View in documentation](modeling_convbert.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...BertConfig     base_model_prefix = "convbert"     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_convbert.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_convbert.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...n_embeddings, config.embedding_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.emb...

[View in documentation](modeling_convbert.py_docs.md)

### `token_type_ids`

Occurrences: 37

Context: ...     )         self.register_buffer(             "token_type_ids", torch.zeros(self.position_ids.size(), dtype=tor...

[View in documentation](modeling_convbert.py_docs.md)

### `torch`

Occurrences: 126

Context: ...llable from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_convbert.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_convbert.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_convbert.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_convbert.py_docs.md)

### `transformers.models.xlm.modeling_xlm.XLMSequenceSummary`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.xlm.modeling_xlm.XLMSequenceSummary with XLM->ConvBert class ConvBertSequenceSummary(...

[View in documentation](modeling_convbert.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.embedding_size)          self.LayerNorm =...

[View in documentation](modeling_convbert.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_convbert.py_docs.md)

### `use_return_dict`

Occurrences: 6

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_convbert.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...ze).transpose(             1, 2         )         value_layer = mixed_value_layer.view(             batch_size,...

[View in documentation](modeling_convbert.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.embedding_size, padding_idx=config.pad_to...

[View in documentation](modeling_convbert.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_convbert.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_convbert.py_docs.md)

### `word_embeddings`

Occurrences: 7

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.embeddin...

[View in documentation](modeling_convbert.py_docs.md)

