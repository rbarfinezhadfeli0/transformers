# Keywords: modeling_layoutlm.py

**File**: `src/transformers/models/layoutlm/modeling_layoutlm.py`
**Keywords extracted**: 216

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_layoutlm.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import app...

[View in documentation](modeling_layoutlm.py_docs.md)

### `AlignText`

Occurrences: 4

Context: ....align.modeling_align.AlignTextSelfAttention with AlignText->LayoutLM class LayoutLMSelfAttention(nn.Module):...

[View in documentation](modeling_layoutlm.py_docs.md)

### `AlignTextAttention`

Occurrences: 1

Context: ...ied from transformers.models.align.modeling_align.AlignTextAttention with AlignText->LayoutLM class LayoutLMAttention(...

[View in documentation](modeling_layoutlm.py_docs.md)

### `AlignTextEncoder`

Occurrences: 1

Context: ...ied from transformers.models.align.modeling_align.AlignTextEncoder with AlignText->LayoutLM class LayoutLMEncoder(nn...

[View in documentation](modeling_layoutlm.py_docs.md)

### `AlignTextLayer`

Occurrences: 1

Context: ...ied from transformers.models.align.modeling_align.AlignTextLayer with AlignText->LayoutLM class LayoutLMLayer(Grad...

[View in documentation](modeling_layoutlm.py_docs.md)

### `AlignTextSelfAttention`

Occurrences: 1

Context: ...ied from transformers.models.align.modeling_align.AlignTextSelfAttention with AlignText->LayoutLM class LayoutLMSelfAttent...

[View in documentation](modeling_layoutlm.py_docs.md)

### `AutoTokenizer`

Occurrences: 10

Context: ...   ```python         >>> from transformers import AutoTokenizer, LayoutLMModel         >>> import torch          ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_layoutlm.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     MaskedLMOutp...

[View in documentation](modeling_layoutlm.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 3

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     MaskedLMOutput,     QuestionAnsweringModelOu...

[View in documentation](modeling_layoutlm.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate class LayoutLMIntermediate(nn.Module):     def __...

[View in documentation](modeling_layoutlm.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput with Bert->LayoutLM class LayoutLMOutput(nn.Modul...

[View in documentation](modeling_layoutlm.py_docs.md)

### `BertPooler`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPooler class LayoutLMPooler(nn.Module):     def __init__...

[View in documentation](modeling_layoutlm.py_docs.md)

### `BertPredictionHeadTransform`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPredictionHeadTransform with Bert->LayoutLM class LayoutLMPredictionHeadT...

[View in documentation](modeling_layoutlm.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->LayoutLM class LayoutLMSelfOutput(nn.M...

[View in documentation](modeling_layoutlm.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...h LayoutLM model."""  from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 5

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `FloatTensor`

Occurrences: 14

Context: ...ch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         output_attentions: Optional[bool...

[View in documentation](modeling_layoutlm.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_layoutlm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...osoft Research Asia LayoutLM Team Authors and the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_layoutlm.py_docs.md)

### `IndexError`

Occurrences: 2

Context: ...position_embeddings(bbox[:, :, 3])         except IndexError as e:             raise IndexError("The `bbox`coo...

[View in documentation](modeling_layoutlm.py_docs.md)

### `LayerNorm`

Occurrences: 12

Context: ...ing.get_logger(__name__)   LayoutLMLayerNorm = nn.LayerNorm   class LayoutLMEmbeddings(nn.Module):     """Con...

[View in documentation](modeling_layoutlm.py_docs.md)

### `LayoutLMAttention`

Occurrences: 2

Context: ...AlignTextAttention with AlignText->LayoutLM class LayoutLMAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `LayoutLMConfig`

Occurrences: 2

Context: ...uple, logging from .configuration_layoutlm import LayoutLMConfig   logger = logging.get_logger(__name__)   LayoutL...

[View in documentation](modeling_layoutlm.py_docs.md)

### `LayoutLMEmbeddings`

Occurrences: 2

Context: ...ame__)   LayoutLMLayerNorm = nn.LayerNorm   class LayoutLMEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `LayoutLMEncoder`

Occurrences: 2

Context: ...n.AlignTextEncoder with AlignText->LayoutLM class LayoutLMEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `LayoutLMForMaskedLM`

Occurrences: 4

Context: ...uts.attentions,         )   @auto_docstring class LayoutLMForMaskedLM(LayoutLMPreTrainedModel):     _tied_weights_keys ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `LayoutLMForQuestionAnswering`

Occurrences: 4

Context: ...uts.attentions,         )   @auto_docstring class LayoutLMForQuestionAnswering(LayoutLMPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `LayoutLMForSequenceClassification`

Occurrences: 4

Context: ....edu/~aharley/rvl-cdip/) dataset.     """ ) class LayoutLMForSequenceClassification(LayoutLMPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `LayoutLMForTokenClassification`

Occurrences: 4

Context: ...//rrc.cvc.uab.es/?ch=13) dataset.     """ ) class LayoutLMForTokenClassification(LayoutLMPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `LayoutLMIntermediate`

Occurrences: 2

Context: ....models.bert.modeling_bert.BertIntermediate class LayoutLMIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `LayoutLMLMPredictionHead`

Occurrences: 3

Context: ...rt.BertLMPredictionHead with Bert->LayoutLM class LayoutLMLMPredictionHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `LayoutLMLayer`

Occurrences: 2

Context: ...ign.AlignTextLayer with AlignText->LayoutLM class LayoutLMLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_layoutlm.py_docs.md)

### `LayoutLMModel`

Occurrences: 8

Context: ... init.zeros_(module.bias)   @auto_docstring class LayoutLMModel(LayoutLMPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `LayoutLMOnlyMLMHead`

Occurrences: 2

Context: ...ng_bert.BertOnlyMLMHead with Bert->LayoutLM class LayoutLMOnlyMLMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `LayoutLMOutput`

Occurrences: 2

Context: ...odeling_bert.BertOutput with Bert->LayoutLM class LayoutLMOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `LayoutLMPooler`

Occurrences: 2

Context: ...ormers.models.bert.modeling_bert.BertPooler class LayoutLMPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `LayoutLMPreTrainedModel`

Occurrences: 7

Context: ... return prediction_scores   @auto_docstring class LayoutLMPreTrainedModel(PreTrainedModel):     config: LayoutLMConfig     ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `LayoutLMPredictionHeadTransform`

Occurrences: 2

Context: ...PredictionHeadTransform with Bert->LayoutLM class LayoutLMPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `LayoutLMSelfAttention`

Occurrences: 2

Context: ...nTextSelfAttention with AlignText->LayoutLM class LayoutLMSelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `LayoutLMSelfOutput`

Occurrences: 2

Context: ...ing_bert.BertSelfOutput with Bert->LayoutLM class LayoutLMSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `LongTensor`

Occurrences: 33

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         bbox: Optional[torch.LongTensor]...

[View in documentation](modeling_layoutlm.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([LayoutLMLayer(config) for i in range(config.num_...

[View in documentation](modeling_layoutlm.py_docs.md)

### `Optional`

Occurrences: 62

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_layoutlm.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_layoutlm.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch LayoutLM model."""  from collections.abc import C...

[View in documentation](modeling_layoutlm.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...seModelOutputWithPooling,     MaskedLMOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_layoutlm.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...edLMOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_layoutlm.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_layoutlm.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_layoutlm.py_docs.md)

### `__init__`

Occurrences: 34

Context: ..., position and token_type embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_layoutlm.py_docs.md)

### `add_prefix_space`

Occurrences: 1

Context: ...er.from_pretrained("impira/layoutlm-document-qa", add_prefix_space=True)         >>> model = LayoutLMForQuestionAnsw...

[View in documentation](modeling_layoutlm.py_docs.md)

### `all_head_size`

Occurrences: 4

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_layoutlm.py_docs.md)

### `all_hidden_states`

Occurrences: 6

Context: ...on[tuple[torch.Tensor], BaseModelOutput]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_layoutlm.py_docs.md)

### `all_self_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...ONS, PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import auto_docstring, can_return_t...

[View in documentation](modeling_layoutlm.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...config.attention_probs_dropout_prob)         self.attention_dropout = config.attention_probs_dropout_prob         sel...

[View in documentation](modeling_layoutlm.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_layoutlm.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ates).view(hidden_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_layoutlm.py_docs.md)

### `attention_mask`

Occurrences: 47

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `attention_output`

Occurrences: 7

Context: ...tentions,             **kwargs,         )         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 2

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)         self.attention_dropout = config.attentio...

[View in documentation](modeling_layoutlm.py_docs.md)

### `attn_output`

Occurrences: 9

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_layoutlm.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_layoutlm.py_docs.md)

### `auto_docstring`

Occurrences: 12

Context: ...rt apply_chunking_to_forward from ...utils import auto_docstring, can_return_tuple, logging from .configuration_la...

[View in documentation](modeling_layoutlm.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...(PreTrainedModel):     config: LayoutLMConfig     base_model_prefix = "layoutlm"     supports_gradient_checkpointing ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `batch_size`

Occurrences: 8

Context: ... r"""         bbox (`torch.LongTensor` of shape `(batch_size, sequence_length, 4)`, *optional*):             B...

[View in documentation](modeling_layoutlm.py_docs.md)

### `can_return_tuple`

Occurrences: 7

Context: ...g_to_forward from ...utils import auto_docstring, can_return_tuple, logging from .configuration_layoutlm import Layo...

[View in documentation](modeling_layoutlm.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key.shape[-2]]       ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ... config):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_layoutlm.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... the License. """PyTorch LayoutLM model."""  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_layoutlm.py_docs.md)

### `configuration_layoutlm`

Occurrences: 1

Context: ...t auto_docstring, can_return_tuple, logging from .configuration_layoutlm import LayoutLMConfig   logger = logging.get_logg...

[View in documentation](modeling_layoutlm.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     LayoutLM Model with a sequence classifica...

[View in documentation](modeling_layoutlm.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...er, LayoutLMForQuestionAnswering         >>> from datasets import load_dataset         >>> import torch     ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...ied from transformers.models.align.modeling_align.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_layoutlm.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...tion_mask) * torch.finfo(self.dtype).min          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_layoutlm.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...   inputs_embeds=inputs_embeds,         )         encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...uts.start_logits         >>> end_scores = outputs.end_logits         >>> start, end = word_ids[start_scores.ar...

[View in documentation](modeling_layoutlm.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_layoutlm.py_docs.md)

### `end_scores`

Occurrences: 2

Context: ...> start_scores = outputs.start_logits         >>> end_scores = outputs.end_logits         >>> start, end = wor...

[View in documentation](modeling_layoutlm.py_docs.md)

### `extended_attention_mask`

Occurrences: 6

Context: ...+ (4,), dtype=torch.long, device=device)          extended_attention_mask = attention_mask.unsqueeze(1).unsqueeze(2)       ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_layoutlm.py_docs.md)

### `forward`

Occurrences: 17

Context: ...and((1, -1)), persistent=False         )      def forward(         self,         input_ids=None,         bb...

[View in documentation](modeling_layoutlm.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("microsoft/layoutlm-base-uncased")         >>> mo...

[View in documentation](modeling_layoutlm.py_docs.md)

### `get_input_embeddings`

Occurrences: 5

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_layoutlm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...layoutlm import LayoutLMConfig   logger = logging.get_logger(__name__)   LayoutLMLayerNorm = nn.LayerNorm   cl...

[View in documentation](modeling_layoutlm.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...self.layoutlm.embeddings.word_embeddings      def get_output_embeddings(self):         return self.cls.predictions.decode...

[View in documentation](modeling_layoutlm.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      @can_return_tuple     def forward(  ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `h_position_embeddings`

Occurrences: 4

Context: ...tion_embeddings, config.hidden_size)         self.h_position_embeddings = nn.Embedding(config.max_2d_position_embeddings,...

[View in documentation](modeling_layoutlm.py_docs.md)

### `has_visual_segment_embedding`

Occurrences: 2

Context: ...MPreTrainedModel):     def __init__(self, config, has_visual_segment_embedding=True):         r"""         has_visual_segment_em...

[View in documentation](modeling_layoutlm.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_layoutlm.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)          self.register_buffer(             "posi...

[View in documentation](modeling_layoutlm.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.attention_head_size)   ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `hidden_size`

Occurrences: 29

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.po...

[View in documentation](modeling_layoutlm.py_docs.md)

### `hidden_states`

Occurrences: 66

Context: ...ize**-0.5      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_layoutlm.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_layoutlm.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_layoutlm.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_layoutlm.py_docs.md)

### `input_ids`

Occurrences: 47

Context: ...        )      def forward(         self,         input_ids=None,         bbox=None,         token_type_ids=N...

[View in documentation](modeling_layoutlm.py_docs.md)

### `input_shape`

Occurrences: 12

Context: ... ):         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_layoutlm.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_layoutlm.py_docs.md)

### `inputs_embeds`

Occurrences: 27

Context: ...type_ids=None,         position_ids=None,         inputs_embeds=None,     ):         if input_ids is not None:   ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_layoutlm.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...kenizer(         ...     question.split(), words, is_split_into_words=True, return_token_type_ids=True, return_tensors=...

[View in documentation](modeling_layoutlm.py_docs.md)

### `key_states`

Occurrences: 2

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_states = self.key(hidden_states).view(hidden_shape).tran...

[View in documentation](modeling_layoutlm.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...es,)          return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_layoutlm.py_docs.md)

### `last_hidden_states`

Occurrences: 1

Context: ...ype_ids=token_type_ids         ... )          >>> last_hidden_states = outputs.last_hidden_state         ```"""       ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...() if output_attentions else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_layoutlm.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ... LayoutLMLayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_layoutlm.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...attentions if we output attention weights         layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_layoutlm.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states=hid...

[View in documentation](modeling_layoutlm.py_docs.md)

### `left_position_embeddings`

Occurrences: 2

Context: ...embeddings(position_ids)         try:             left_position_embeddings = self.x_position_embeddings(bbox[:, :, 0])      ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...uestionAnswering         >>> from datasets import load_dataset         >>> import torch          >>> tokenizer =...

[View in documentation](modeling_layoutlm.py_docs.md)

### `loss_fct`

Occurrences: 14

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()             masked_lm_loss =...

[View in documentation](modeling_layoutlm.py_docs.md)

### `lower_position_embeddings`

Occurrences: 2

Context: ....x_position_embeddings(bbox[:, :, 2])             lower_position_embeddings = self.y_position_embeddings(bbox[:, :, 3])      ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `masked_lm_loss`

Occurrences: 3

Context: ...ction_scores = self.cls(sequence_output)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)         self.x_position_embe...

[View in documentation](modeling_layoutlm.py_docs.md)

### `modeling_align`

Occurrences: 5

Context: ...eddings   # Copied from transformers.models.align.modeling_align.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_layoutlm.py_docs.md)

### `modeling_bert`

Occurrences: 7

Context: ... outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->LayoutLM class LayoutLM...

[View in documentation](modeling_layoutlm.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_layoutlm.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_layoutlm.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_layoutlm.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_layoutlm.py_docs.md)

### `new_embeddings`

Occurrences: 3

Context: ...ions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictions.decoder = new_embe...

[View in documentation](modeling_layoutlm.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_layoutlm.py_docs.md)

### `normalized_word_boxes`

Occurrences: 8

Context: ...       >>> words = ["Hello", "world"]         >>> normalized_word_boxes = [637, 773, 693, 782], [698, 773, 733, 782]     ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...List([LayoutLMLayer(config) for i in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.layoutlm = Layou...

[View in documentation](modeling_layoutlm.py_docs.md)

### `output_attentions`

Occurrences: 32

Context: ...mask: Optional[torch.FloatTensor] = None,         output_attentions: Optional[bool] = False,         **kwargs,     ) ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `output_hidden_states`

Occurrences: 23

Context: ...utput_attentions: Optional[bool] = False,         output_hidden_states: Optional[bool] = False,         return_dict: Opt...

[View in documentation](modeling_layoutlm.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_layoutlm.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_layoutlm.py_docs.md)

### `pooled_output`

Occurrences: 10

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_layoutlm.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_layoutlm.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_layoutlm.py_docs.md)

### `position_ids`

Occurrences: 21

Context: ...prob)          self.register_buffer(             "position_ids", torch.arange(config.max_position_embeddings).ex...

[View in documentation](modeling_layoutlm.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_layoutlm.py_docs.md)

### `prediction_scores`

Occurrences: 5

Context: ...ce_output: torch.Tensor) -> torch.Tensor:         prediction_scores = self.predictions(sequence_output)         retur...

[View in documentation](modeling_layoutlm.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_layoutlm.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_layoutlm.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...elf.layoutlm = LayoutLMModel(config)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_layoutlm.py_docs.md)

### `query_states`

Occurrences: 2

Context: ...put_shape, -1, self.attention_head_size)          query_states = self.query(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_layoutlm.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...Dropout(config.hidden_dropout_prob)          self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_layoutlm.py_docs.md)

### `return_dict`

Occurrences: 26

Context: ...ut_hidden_states: Optional[bool] = False,         return_dict: Optional[bool] = True,         **kwargs,     ) -...

[View in documentation](modeling_layoutlm.py_docs.md)

### `return_tensors`

Occurrences: 6

Context: ...        >>> encoding = tokenizer(" ".join(words), return_tensors="pt")         >>> input_ids = encoding["input_ids...

[View in documentation](modeling_layoutlm.py_docs.md)

### `return_token_type_ids`

Occurrences: 1

Context: ...uestion.split(), words, is_split_into_words=True, return_token_type_ids=True, return_tensors="pt"         ... )         >...

[View in documentation](modeling_layoutlm.py_docs.md)

### `right_position_embeddings`

Occurrences: 2

Context: ....y_position_embeddings(bbox[:, :, 1])             right_position_embeddings = self.x_position_embeddings(bbox[:, :, 2])      ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...  **kwargs,     ) -> tuple[torch.Tensor]:         self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...  **kwargs,     ) -> tuple[torch.Tensor]:         self_outputs = self.self(             hidden_states,          ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `sep_token_id`

Occurrences: 1

Context: ...end(boxes[w])         ...     elif i == tokenizer.sep_token_id:         ...         bbox.append([1000] * 4)     ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = LayoutLMAttention(co...

[View in documentation](modeling_layoutlm.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          device = input_ids.devi...

[View in documentation](modeling_layoutlm.py_docs.md)

### `sequence_ids`

Occurrences: 1

Context: ...or i, s, w in zip(encoding.input_ids[0], encoding.sequence_ids(0), encoding.word_ids(0)):         ...     if s =...

[View in documentation](modeling_layoutlm.py_docs.md)

### `sequence_label`

Occurrences: 2

Context: ...>> bbox = torch.tensor([token_boxes])         >>> sequence_label = torch.tensor([1])          >>> outputs = model(...

[View in documentation](modeling_layoutlm.py_docs.md)

### `sequence_length`

Occurrences: 7

Context: ...  bbox (`torch.LongTensor` of shape `(batch_size, sequence_length, 4)`, *optional*):             Bounding boxes of ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `sequence_output`

Occurrences: 13

Context: ...LMLMPredictionHead(config)      def forward(self, sequence_output: torch.Tensor) -> torch.Tensor:         predictio...

[View in documentation](modeling_layoutlm.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_layoutlm.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...     return self.cls.predictions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictio...

[View in documentation](modeling_layoutlm.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_layoutlm.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...= outputs.loss         >>> start_scores = outputs.start_logits         >>> end_scores = outputs.end_logits      ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_layoutlm.py_docs.md)

### `start_scores`

Occurrences: 2

Context: ...ding)         >>> loss = outputs.loss         >>> start_scores = outputs.start_logits         >>> end_scores = o...

[View in documentation](modeling_layoutlm.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...utLMConfig     base_model_prefix = "layoutlm"     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_layoutlm.py_docs.md)

### `token_boxes`

Occurrences: 20

Context: ...773, 693, 782], [698, 773, 733, 782]          >>> token_boxes = []         >>> for word, box in zip(words, norm...

[View in documentation](modeling_layoutlm.py_docs.md)

### `token_labels`

Occurrences: 2

Context: ...>> bbox = torch.tensor([token_boxes])         >>> token_labels = torch.tensor([1, 1, 0, 0]).unsqueeze(0)  # batc...

[View in documentation](modeling_layoutlm.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...tion_embeddings, config.hidden_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_layoutlm.py_docs.md)

### `token_type_ids`

Occurrences: 37

Context: ...       input_ids=None,         bbox=None,         token_type_ids=None,         position_ids=None,         inputs_e...

[View in documentation](modeling_layoutlm.py_docs.md)

### `torch`

Occurrences: 104

Context: ...llable from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_layoutlm.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_layoutlm.py_docs.md)

### `total_loss`

Occurrences: 3

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_layoutlm.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `transformers`

Occurrences: 17

Context: ...ddings)         return embeddings   # Copied from transformers.models.align.modeling_align.eager_attention_forwa...

[View in documentation](modeling_layoutlm.py_docs.md)

### `transformers.models.align.modeling_align.AlignTextAttention`

Occurrences: 1

Context: ...sor)         return hidden_states   # Copied from transformers.models.align.modeling_align.AlignTextAttention with AlignText->LayoutLM class LayoutLMAttention(...

[View in documentation](modeling_layoutlm.py_docs.md)

### `transformers.models.align.modeling_align.AlignTextEncoder`

Occurrences: 1

Context: ...tput)         return layer_output   # Copied from transformers.models.align.modeling_align.AlignTextEncoder with AlignText->LayoutLM class LayoutLMEncoder(nn...

[View in documentation](modeling_layoutlm.py_docs.md)

### `transformers.models.align.modeling_align.AlignTextLayer`

Occurrences: 1

Context: ...sor)         return hidden_states   # Copied from transformers.models.align.modeling_align.AlignTextLayer with AlignText->LayoutLM class LayoutLMLayer(Grad...

[View in documentation](modeling_layoutlm.py_docs.md)

### `transformers.models.align.modeling_align.AlignTextSelfAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.align.modeling_align.AlignTextSelfAttention with AlignText->LayoutLM class LayoutLMSelfAttent...

[View in documentation](modeling_layoutlm.py_docs.md)

### `transformers.models.align.modeling_align.eager_attention_forward`

Occurrences: 1

Context: ...ddings)         return embeddings   # Copied from transformers.models.align.modeling_align.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_layoutlm.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate class LayoutLMIntermediate(nn.Module):     def __...

[View in documentation](modeling_layoutlm.py_docs.md)

### `transformers.models.bert.modeling_bert.BertLMPredictionHead`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertLMPredictionHead with Bert->LayoutLM class LayoutLMLMPredictionHea...

[View in documentation](modeling_layoutlm.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOnlyMLMHead`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOnlyMLMHead with Bert->LayoutLM class LayoutLMOnlyMLMHead(nn....

[View in documentation](modeling_layoutlm.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput with Bert->LayoutLM class LayoutLMOutput(nn.Modul...

[View in documentation](modeling_layoutlm.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPooler`

Occurrences: 1

Context: ...ns=all_self_attentions,         )   # Copied from transformers.models.bert.modeling_bert.BertPooler class LayoutLMPooler(nn.Module):     def __init__...

[View in documentation](modeling_layoutlm.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPredictionHeadTransform`

Occurrences: 1

Context: ...put)         return pooled_output   # Copied from transformers.models.bert.modeling_bert.BertPredictionHeadTransform with Bert->LayoutLM class LayoutLMPredictionHeadT...

[View in documentation](modeling_layoutlm.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfOutput`

Occurrences: 1

Context: ...n_output,)         return outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->LayoutLM class LayoutLMSelfOutput(nn.M...

[View in documentation](modeling_layoutlm.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = La...

[View in documentation](modeling_layoutlm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_layoutlm.py_docs.md)

### `upper_position_embeddings`

Occurrences: 2

Context: ....x_position_embeddings(bbox[:, :, 0])             upper_position_embeddings = self.y_position_embeddings(bbox[:, :, 1])      ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `use_return_dict`

Occurrences: 5

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_layoutlm.py_docs.md)

### `value_states`

Occurrences: 2

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.value(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_layoutlm.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_layoutlm.py_docs.md)

### `w_position_embeddings`

Occurrences: 4

Context: ...tion_embeddings, config.hidden_size)         self.w_position_embeddings = nn.Embedding(config.max_2d_position_embeddings,...

[View in documentation](modeling_layoutlm.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_layoutlm.py_docs.md)

### `word`

Occurrences: 9

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `word_embeddings`

Occurrences: 9

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_layoutlm.py_docs.md)

### `word_ids`

Occurrences: 5

Context: ....input_ids[0], encoding.sequence_ids(0), encoding.word_ids(0)):         ...     if s == 1:         ...      ...

[View in documentation](modeling_layoutlm.py_docs.md)

### `word_tokens`

Occurrences: 8

Context: ...ip(words, normalized_word_boxes):         ...     word_tokens = tokenizer.tokenize(word)         ...     token_...

[View in documentation](modeling_layoutlm.py_docs.md)

### `words_embeddings`

Occurrences: 2

Context: ...embeds = self.word_embeddings(input_ids)          words_embeddings = inputs_embeds         position_embeddings = sel...

[View in documentation](modeling_layoutlm.py_docs.md)

### `x_position_embeddings`

Occurrences: 3

Context: ...tion_embeddings, config.hidden_size)         self.x_position_embeddings = nn.Embedding(config.max_2d_position_embeddings,...

[View in documentation](modeling_layoutlm.py_docs.md)

### `y_position_embeddings`

Occurrences: 3

Context: ...tion_embeddings, config.hidden_size)         self.y_position_embeddings = nn.Embedding(config.max_2d_position_embeddings,...

[View in documentation](modeling_layoutlm.py_docs.md)

