# Keywords: modeling_splinter.py

**File**: `src/transformers/models/splinter/modeling_splinter.py`
**Keywords extracted**: 191

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...port CrossEntropyLoss  from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_splinter.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...nsweringModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import app...

[View in documentation](modeling_splinter.py_docs.md)

### `AlignText`

Occurrences: 4

Context: ....align.modeling_align.AlignTextSelfAttention with AlignText->Splinter class SplinterSelfAttention(nn.Module):...

[View in documentation](modeling_splinter.py_docs.md)

### `AlignTextAttention`

Occurrences: 1

Context: ...ied from transformers.models.align.modeling_align.AlignTextAttention with AlignText->Splinter class SplinterAttention(...

[View in documentation](modeling_splinter.py_docs.md)

### `AlignTextEncoder`

Occurrences: 1

Context: ...ied from transformers.models.align.modeling_align.AlignTextEncoder with AlignText->Splinter class SplinterEncoder(nn...

[View in documentation](modeling_splinter.py_docs.md)

### `AlignTextLayer`

Occurrences: 1

Context: ...ied from transformers.models.align.modeling_align.AlignTextLayer with AlignText->Splinter class SplinterLayer(Grad...

[View in documentation](modeling_splinter.py_docs.md)

### `AlignTextSelfAttention`

Occurrences: 1

Context: ...ied from transformers.models.align.modeling_align.AlignTextSelfAttention with AlignText->Splinter class SplinterSelfAttent...

[View in documentation](modeling_splinter.py_docs.md)

### `AutoTokenizer`

Occurrences: 1

Context: ...ary.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_splinter.py_docs.md)

### `BaseModelOutput`

Occurrences: 5

Context: ...heckpointingLayer from ...modeling_outputs import BaseModelOutput, ModelOutput, QuestionAnsweringModelOutput from ....

[View in documentation](modeling_splinter.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->Splinter class SplinterIntermediate(nn...

[View in documentation](modeling_splinter.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput with Bert->Splinter class SplinterOutput(nn.Modul...

[View in documentation](modeling_splinter.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->Splinter class SplinterSelfOutput(nn.M...

[View in documentation](modeling_splinter.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...h Splinter model."""  from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_splinter.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 3

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss  from ...activations import ACT2FN from ...modeli...

[View in documentation](modeling_splinter.py_docs.md)

### `FloatTensor`

Occurrences: 14

Context: ...or] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,     ) -> tuple:         if input_ids is ...

[View in documentation](modeling_splinter.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ...

[View in documentation](modeling_splinter.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...pyright 2021 Tel AViv University, AllenAI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_splinter.py_docs.md)

### `LayerNorm`

Occurrences: 12

Context: ...ype_vocab_size, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_splinter.py_docs.md)

### `LongTensor`

Occurrences: 20

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modeling_splinter.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ... from ...modeling_outputs import BaseModelOutput, ModelOutput, QuestionAnsweringModelOutput from ...modeling_ut...

[View in documentation](modeling_splinter.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([SplinterLayer(config) for i in range(config.num_...

[View in documentation](modeling_splinter.py_docs.md)

### `Optional`

Occurrences: 51

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_splinter.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_splinter.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_splinter.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Splinter model."""  from collections.abc import C...

[View in documentation](modeling_splinter.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...ling_outputs import BaseModelOutput, ModelOutput, QuestionAnsweringModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCT...

[View in documentation](modeling_splinter.py_docs.md)

### `QuestionAwareSpanSelectionHead`

Occurrences: 3

Context: ...dden_states)         return hidden_states   class QuestionAwareSpanSelectionHead(nn.Module):     """     Implementation of Questio...

[View in documentation](modeling_splinter.py_docs.md)

### `SoftMax`

Occurrences: 2

Context: ...ence_length)`):         Span-start scores (before SoftMax).     end_logits (`torch.FloatTensor` of shape `(...

[View in documentation](modeling_splinter.py_docs.md)

### `SplinterAttention`

Occurrences: 2

Context: ...AlignTextAttention with AlignText->Splinter class SplinterAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_splinter.py_docs.md)

### `SplinterConfig`

Occurrences: 2

Context: ...   logging, ) from .configuration_splinter import SplinterConfig   logger = logging.get_logger(__name__)   class S...

[View in documentation](modeling_splinter.py_docs.md)

### `SplinterEmbeddings`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class SplinterEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_splinter.py_docs.md)

### `SplinterEncoder`

Occurrences: 2

Context: ...n.AlignTextEncoder with AlignText->Splinter class SplinterEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_splinter.py_docs.md)

### `SplinterForPreTraining`

Occurrences: 2

Context: ...s of recurring spans     instead.     """ ) class SplinterForPreTraining(SplinterPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_splinter.py_docs.md)

### `SplinterForPreTrainingOutput`

Occurrences: 3

Context: ...linter as a span selection model.     """ ) class SplinterForPreTrainingOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_splinter.py_docs.md)

### `SplinterForQuestionAnswering`

Occurrences: 2

Context: ... start_logits, end_logits   @auto_docstring class SplinterForQuestionAnswering(SplinterPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_splinter.py_docs.md)

### `SplinterFullyConnectedLayer`

Occurrences: 5

Context: ...ons=encoder_outputs.attentions,         )   class SplinterFullyConnectedLayer(nn.Module):     def __init__(self, input_dim, out...

[View in documentation](modeling_splinter.py_docs.md)

### `SplinterIntermediate`

Occurrences: 2

Context: ...g_bert.BertIntermediate with Bert->Splinter class SplinterIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_splinter.py_docs.md)

### `SplinterLayer`

Occurrences: 3

Context: ...ign.AlignTextLayer with AlignText->Splinter class SplinterLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_splinter.py_docs.md)

### `SplinterModel`

Occurrences: 4

Context: ...ient_checkpointing = True   @auto_docstring class SplinterModel(SplinterPreTrainedModel):     """     The model i...

[View in documentation](modeling_splinter.py_docs.md)

### `SplinterOutput`

Occurrences: 2

Context: ...odeling_bert.BertOutput with Bert->Splinter class SplinterOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_splinter.py_docs.md)

### `SplinterPreTrainedModel`

Occurrences: 5

Context: ...elf_attentions,         )   @auto_docstring class SplinterPreTrainedModel(PreTrainedModel):     config: SplinterConfig     ...

[View in documentation](modeling_splinter.py_docs.md)

### `SplinterSelfAttention`

Occurrences: 2

Context: ...nTextSelfAttention with AlignText->Splinter class SplinterSelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_splinter.py_docs.md)

### `SplinterSelfOutput`

Occurrences: 2

Context: ...ing_bert.BertSelfOutput with Bert->Splinter class SplinterSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_splinter.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ... and end_positions is not None:             raise TypeError("question_positions must be specified in order to...

[View in documentation](modeling_splinter.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_splinter.py_docs.md)

### `__init__`

Occurrences: 26

Context: ..., position and token_type embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_splinter.py_docs.md)

### `_prepare_question_positions`

Occurrences: 2

Context: ...ns is None:             question_positions = self._prepare_question_positions(input_ids)          outputs = self.splinter(     ...

[View in documentation](modeling_splinter.py_docs.md)

### `act_fn`

Occurrences: 2

Context: ...ear(self.input_dim, self.output_dim)         self.act_fn = ACT2FN[hidden_act]         self.LayerNorm = nn....

[View in documentation](modeling_splinter.py_docs.md)

### `all_head_size`

Occurrences: 4

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_splinter.py_docs.md)

### `all_hidden_states`

Occurrences: 6

Context: ...on[tuple[torch.Tensor], BaseModelOutput]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_splinter.py_docs.md)

### `all_self_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_splinter.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...ONS, PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import (     auto_docstring,     ca...

[View in documentation](modeling_splinter.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...config.attention_probs_dropout_prob)         self.attention_dropout = config.attention_probs_dropout_prob         sel...

[View in documentation](modeling_splinter.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_splinter.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ates).view(hidden_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_splinter.py_docs.md)

### `attention_mask`

Occurrences: 31

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_splinter.py_docs.md)

### `attention_mask_for_each_question`

Occurrences: 3

Context: ...       if attention_mask is not None:             attention_mask_for_each_question = attention_mask.unsqueeze(1).expand(            ...

[View in documentation](modeling_splinter.py_docs.md)

### `attention_output`

Occurrences: 7

Context: ...tentions,             **kwargs,         )         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_splinter.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 2

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)         self.attention_dropout = config.attentio...

[View in documentation](modeling_splinter.py_docs.md)

### `attn_output`

Occurrences: 9

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_splinter.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_splinter.py_docs.md)

### `auto_docstring`

Occurrences: 9

Context: ...ly_chunking_to_forward from ...utils import (     auto_docstring,     can_return_tuple,     logging, ) from .confi...

[View in documentation](modeling_splinter.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...(PreTrainedModel):     config: SplinterConfig     base_model_prefix = "splinter"     supports_gradient_checkpointing ...

[View in documentation](modeling_splinter.py_docs.md)

### `batch_size`

Occurrences: 37

Context: ...     token_type_ids (`torch.LongTensor` of shape `batch_size, sequence_length`, *optional*):             Segme...

[View in documentation](modeling_splinter.py_docs.md)

### `can_return_tuple`

Occurrences: 3

Context: ...rd from ...utils import (     auto_docstring,     can_return_tuple,     logging, ) from .configuration_splinter impo...

[View in documentation](modeling_splinter.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key.shape[-2]]       ...

[View in documentation](modeling_splinter.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ... config):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_splinter.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... the License. """PyTorch Splinter model."""  from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_splinter.py_docs.md)

### `configuration_splinter`

Occurrences: 1

Context: ...tring,     can_return_tuple,     logging, ) from .configuration_splinter import SplinterConfig   logger = logging.get_logg...

[View in documentation](modeling_splinter.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...ions,         )   @dataclass @auto_docstring(     custom_intro="""     Class for outputs of Splinter as a span s...

[View in documentation](modeling_splinter.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_splinter.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_splinter.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...ied from transformers.models.align.modeling_align.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_splinter.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...ention_mask(attention_mask, input_shape)          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_splinter.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_splinter.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...   inputs_embeds=inputs_embeds,         )         encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_splinter.py_docs.md)

### `end_classifier`

Occurrences: 2

Context: ...ize, config.hidden_size, bias=False)         self.end_classifier = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_splinter.py_docs.md)

### `end_logits`

Occurrences: 26

Context: ...     end_reps = end_reps.permute(0, 2, 1)         end_logits = torch.matmul(hidden_states, end_reps)          ...

[View in documentation](modeling_splinter.py_docs.md)

### `end_loss`

Occurrences: 4

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_splinter.py_docs.md)

### `end_positions`

Occurrences: 13

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_splinter.py_docs.md)

### `end_reps`

Occurrences: 4

Context: ...(inputs)  # [batch_size, seq_length, dim]         end_reps = self.end_transform(inputs)  # [batch_size, seq_...

[View in documentation](modeling_splinter.py_docs.md)

### `end_transform`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.end_transform = SplinterFullyConnectedLayer(config.hidden_size,...

[View in documentation](modeling_splinter.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ...ed to make it broadcastable to all heads.         extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(...

[View in documentation](modeling_splinter.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_splinter.py_docs.md)

### `flat_positions`

Occurrences: 2

Context: ...ids: torch.Tensor) -> torch.Tensor:         rows, flat_positions = torch.where(input_ids == self.config.question_t...

[View in documentation](modeling_splinter.py_docs.md)

### `forward`

Occurrences: 13

Context: ...and((1, -1)), persistent=False         )      def forward(         self,         input_ids: Optional[torch....

[View in documentation](modeling_splinter.py_docs.md)

### `from`

Occurrences: 21

Context: ...under the License. """PyTorch Splinter model."""  from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_splinter.py_docs.md)

### `from_seq_length`

Occurrences: 1

Context: ... a self-attention mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case...

[View in documentation](modeling_splinter.py_docs.md)

### `gathered_reps`

Occurrences: 3

Context: ... dim)  # [batch_size, num_positions, dim]         gathered_reps = torch.gather(inputs, dim=1, index=index)  # [ba...

[View in documentation](modeling_splinter.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...     extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(attention_mask, input_shape)          embedding_o...

[View in documentation](modeling_splinter.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_splinter.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...splinter import SplinterConfig   logger = logging.get_logger(__name__)   class SplinterEmbeddings(nn.Module): ...

[View in documentation](modeling_splinter.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      @can_return_tuple     def forward(  ...

[View in documentation](modeling_splinter.py_docs.md)

### `hidden_act`

Occurrences: 5

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_splinter.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 3

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is...

[View in documentation](modeling_splinter.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.attention_head_size)   ...

[View in documentation](modeling_splinter.py_docs.md)

### `hidden_size`

Occurrences: 29

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.po...

[View in documentation](modeling_splinter.py_docs.md)

### `hidden_states`

Occurrences: 57

Context: ...ize**-0.5      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_splinter.py_docs.md)

### `ignore_index`

Occurrences: 2

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_splinter.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_splinter.py_docs.md)

### `input_dim`

Occurrences: 4

Context: ...ConnectedLayer(nn.Module):     def __init__(self, input_dim, output_dim, hidden_act="gelu"):         super()....

[View in documentation](modeling_splinter.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...eError("question_positions must be specified when input_embeds is used")          elif question_positions is Non...

[View in documentation](modeling_splinter.py_docs.md)

### `input_ids`

Occurrences: 30

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         token...

[View in documentation](modeling_splinter.py_docs.md)

### `input_shape`

Occurrences: 12

Context: ...le:         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_splinter.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_splinter.py_docs.md)

### `inputs_embeds`

Occurrences: 24

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,     ) -> tup...

[View in documentation](modeling_splinter.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_splinter.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_splinter.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_splinter.py_docs.md)

### `key_states`

Occurrences: 2

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_states = self.key(hidden_states).view(hidden_shape).tran...

[View in documentation](modeling_splinter.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...es,)          return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_splinter.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...() if output_attentions else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_splinter.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_splinter.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...attentions if we output attention weights         layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_splinter.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states=hid...

[View in documentation](modeling_splinter.py_docs.md)

### `loss_fct`

Occurrences: 6

Context: ...d_positions.clamp_(0, ignored_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)   ...

[View in documentation](modeling_splinter.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)         self.token_type_embe...

[View in documentation](modeling_splinter.py_docs.md)

### `modeling_align`

Occurrences: 5

Context: ...eddings   # Copied from transformers.models.align.modeling_align.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_splinter.py_docs.md)

### `modeling_bert`

Occurrences: 3

Context: ... outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->Splinter class Splinter...

[View in documentation](modeling_splinter.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...pyLoss  from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_splinter.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import BaseModelOutput, ModelOutput, QuestionAnsw...

[View in documentation](modeling_splinter.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ModelOutput, QuestionAnsweringModelOutput from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_splinter.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_splinter.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...List([SplinterLayer(config) for i in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_splinter.py_docs.md)

### `num_positions`

Occurrences: 5

Context: ...s.unsqueeze(-1).repeat(1, 1, dim)  # [batch_size, num_positions, dim]         gathered_reps = torch.gather(inputs...

[View in documentation](modeling_splinter.py_docs.md)

### `num_questions`

Occurrences: 23

Context: ...itions (`torch.LongTensor` of shape `(batch_size, num_questions)`, *optional*):             The positions of all ...

[View in documentation](modeling_splinter.py_docs.md)

### `output_attentions`

Occurrences: 26

Context: ...mask: Optional[torch.FloatTensor] = None,         output_attentions: Optional[bool] = False,         **kwargs,     ) ...

[View in documentation](modeling_splinter.py_docs.md)

### `output_dim`

Occurrences: 5

Context: ...yer(nn.Module):     def __init__(self, input_dim, output_dim, hidden_act="gelu"):         super().__init__()  ...

[View in documentation](modeling_splinter.py_docs.md)

### `output_hidden_states`

Occurrences: 17

Context: ...utput_attentions: Optional[bool] = False,         output_hidden_states: Optional[bool] = False,         return_dict: Opt...

[View in documentation](modeling_splinter.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_splinter.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_splinter.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_splinter.py_docs.md)

### `position_ids`

Occurrences: 20

Context: ...nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_splinter.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_splinter.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_splinter.py_docs.md)

### `query_end_reps`

Occurrences: 2

Context: ...reps)  # [batch_size, num_positions, dim]         query_end_reps = self.query_end_transform(gathered_reps)  # [bat...

[View in documentation](modeling_splinter.py_docs.md)

### `query_end_transform`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.query_end_transform = SplinterFullyConnectedLayer(config.hidden_size,...

[View in documentation](modeling_splinter.py_docs.md)

### `query_start_reps`

Occurrences: 2

Context: ...dex)  # [batch_size, num_positions, dim]          query_start_reps = self.query_start_transform(gathered_reps)  # [b...

[View in documentation](modeling_splinter.py_docs.md)

### `query_start_transform`

Occurrences: 2

Context: ...config):         super().__init__()          self.query_start_transform = SplinterFullyConnectedLayer(config.hidden_size,...

[View in documentation](modeling_splinter.py_docs.md)

### `query_states`

Occurrences: 2

Context: ...put_shape, -1, self.attention_head_size)          query_states = self.query(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_splinter.py_docs.md)

### `question_position_for_each_example`

Occurrences: 3

Context: ...        if input_ids is not None:                 question_position_for_each_example = torch.argmax(                     (torch.eq(inp...

[View in documentation](modeling_splinter.py_docs.md)

### `question_positions`

Occurrences: 15

Context: ...      return_dict: Optional[bool] = None,         question_positions: Optional[torch.LongTensor] = None,     ) -> Unio...

[View in documentation](modeling_splinter.py_docs.md)

### `question_positions_were_none`

Occurrences: 3

Context: ...ot None else self.config.use_return_dict          question_positions_were_none = False         if question_positions is None:   ...

[View in documentation](modeling_splinter.py_docs.md)

### `question_token_id`

Occurrences: 6

Context: ...estionAwareSpanSelectionHead(config)         self.question_token_id = config.question_token_id          # Initialize ...

[View in documentation](modeling_splinter.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_splinter.py_docs.md)

### `return_dict`

Occurrences: 20

Context: ...ut_hidden_states: Optional[bool] = False,         return_dict: Optional[bool] = True,         **kwargs,     ) -...

[View in documentation](modeling_splinter.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...  **kwargs,     ) -> tuple[torch.Tensor]:         self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_splinter.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...  **kwargs,     ) -> tuple[torch.Tensor]:         self_outputs = self.self(             hidden_states,          ...

[View in documentation](modeling_splinter.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = SplinterAttention(co...

[View in documentation](modeling_splinter.py_docs.md)

### `seq_length`

Occurrences: 7

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_splinter.py_docs.md)

### `sequence_length`

Occurrences: 24

Context: ...ype_ids (`torch.LongTensor` of shape `batch_size, sequence_length`, *optional*):             Segment token indices ...

[View in documentation](modeling_splinter.py_docs.md)

### `sequence_output`

Occurrences: 7

Context: ...,             return_dict=True,         )         sequence_output = encoder_outputs[0]          return BaseModelOut...

[View in documentation](modeling_splinter.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_splinter.py_docs.md)

### `splinter_qass`

Occurrences: 4

Context: ...elf.splinter = SplinterModel(config)         self.splinter_qass = QuestionAwareSpanSelectionHead(config)         ...

[View in documentation](modeling_splinter.py_docs.md)

### `start_classifier`

Occurrences: 2

Context: ...ig.hidden_size, config.hidden_size)          self.start_classifier = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_splinter.py_docs.md)

### `start_logits`

Occurrences: 27

Context: ...0, 2, 1)  # [batch_size, dim, seq_length]         start_logits = torch.matmul(hidden_states, start_reps)        ...

[View in documentation](modeling_splinter.py_docs.md)

### `start_loss`

Occurrences: 4

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_splinter.py_docs.md)

### `start_positions`

Occurrences: 13

Context: ...ts_embeds: Optional[torch.Tensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_splinter.py_docs.md)

### `start_reps`

Occurrences: 4

Context: ...reps)  # [batch_size, num_positions, dim]         start_reps = self.start_transform(inputs)  # [batch_size, se...

[View in documentation](modeling_splinter.py_docs.md)

### `start_transform`

Occurrences: 2

Context: ...fig.hidden_size, config.hidden_size)         self.start_transform = SplinterFullyConnectedLayer(config.hidden_size,...

[View in documentation](modeling_splinter.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...nterConfig     base_model_prefix = "splinter"     supports_gradient_checkpointing = True   @auto_docstring class SplinterModel(Spli...

[View in documentation](modeling_splinter.py_docs.md)

### `to_seq_length`

Occurrences: 1

Context: ... mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case we just need t...

[View in documentation](modeling_splinter.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_splinter.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...tion_embeddings, config.hidden_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_splinter.py_docs.md)

### `token_type_ids`

Occurrences: 18

Context: ...t_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_splinter.py_docs.md)

### `torch`

Occurrences: 103

Context: ...aclass from typing import Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_splinter.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss  from ...activations impo...

[View in documentation](modeling_splinter.py_docs.md)

### `total_loss`

Occurrences: 10

Context: ...ask) * torch.finfo(end_logits.dtype).min          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_splinter.py_docs.md)

### `transformers.models.align.modeling_align.AlignTextAttention`

Occurrences: 1

Context: ...sor)         return hidden_states   # Copied from transformers.models.align.modeling_align.AlignTextAttention with AlignText->Splinter class SplinterAttention(...

[View in documentation](modeling_splinter.py_docs.md)

### `transformers.models.align.modeling_align.AlignTextEncoder`

Occurrences: 1

Context: ...tput)         return layer_output   # Copied from transformers.models.align.modeling_align.AlignTextEncoder with AlignText->Splinter class SplinterEncoder(nn...

[View in documentation](modeling_splinter.py_docs.md)

### `transformers.models.align.modeling_align.AlignTextLayer`

Occurrences: 1

Context: ...sor)         return hidden_states   # Copied from transformers.models.align.modeling_align.AlignTextLayer with AlignText->Splinter class SplinterLayer(Grad...

[View in documentation](modeling_splinter.py_docs.md)

### `transformers.models.align.modeling_align.AlignTextSelfAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.align.modeling_align.AlignTextSelfAttention with AlignText->Splinter class SplinterSelfAttent...

[View in documentation](modeling_splinter.py_docs.md)

### `transformers.models.align.modeling_align.eager_attention_forward`

Occurrences: 1

Context: ...ddings)         return embeddings   # Copied from transformers.models.align.modeling_align.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_splinter.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->Splinter class SplinterIntermediate(nn...

[View in documentation](modeling_splinter.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput with Bert->Splinter class SplinterOutput(nn.Modul...

[View in documentation](modeling_splinter.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfOutput`

Occurrences: 1

Context: ...n_output,)         return outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->Splinter class SplinterSelfOutput(nn.M...

[View in documentation](modeling_splinter.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_splinter.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_splinter.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_splinter.py_docs.md)

### `value_states`

Occurrences: 2

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.value(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_splinter.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_splinter.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_splinter.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_splinter.py_docs.md)

### `word_embeddings`

Occurrences: 4

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_splinter.py_docs.md)

