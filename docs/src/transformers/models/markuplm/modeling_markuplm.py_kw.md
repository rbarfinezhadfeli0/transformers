# Keywords: modeling_markuplm.py

**File**: `src/transformers/models/markuplm/modeling_markuplm.py`
**Keywords extracted**: 236

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_markuplm.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import app...

[View in documentation](modeling_markuplm.py_docs.md)

### `AlignText`

Occurrences: 4

Context: ....align.modeling_align.AlignTextSelfAttention with AlignText->MarkupLM class MarkupLMSelfAttention(nn.Module):...

[View in documentation](modeling_markuplm.py_docs.md)

### `AlignTextAttention`

Occurrences: 1

Context: ...ied from transformers.models.align.modeling_align.AlignTextAttention with AlignText->MarkupLM class MarkupLMAttention(...

[View in documentation](modeling_markuplm.py_docs.md)

### `AlignTextEncoder`

Occurrences: 1

Context: ...ied from transformers.models.align.modeling_align.AlignTextEncoder with AlignText->MarkupLM class MarkupLMEncoder(nn...

[View in documentation](modeling_markuplm.py_docs.md)

### `AlignTextLayer`

Occurrences: 1

Context: ...ied from transformers.models.align.modeling_align.AlignTextLayer with AlignText->MarkupLM class MarkupLMLayer(Grad...

[View in documentation](modeling_markuplm.py_docs.md)

### `AlignTextSelfAttention`

Occurrences: 1

Context: ...ied from transformers.models.align.modeling_align.AlignTextSelfAttention with AlignText->MarkupLM class MarkupLMSelfAttent...

[View in documentation](modeling_markuplm.py_docs.md)

### `AutoModelForSequenceClassification`

Occurrences: 2

Context: ...      >>> from transformers import AutoProcessor, AutoModelForSequenceClassification         >>> import torch          >>> processor =...

[View in documentation](modeling_markuplm.py_docs.md)

### `AutoModelForTokenClassification`

Occurrences: 2

Context: ...      >>> from transformers import AutoProcessor, AutoModelForTokenClassification         >>> import torch          >>> processor =...

[View in documentation](modeling_markuplm.py_docs.md)

### `AutoProcessor`

Occurrences: 8

Context: ...   ```python         >>> from transformers import AutoProcessor, MarkupLMModel          >>> processor = AutoProce...

[View in documentation](modeling_markuplm.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_markuplm.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     MaskedLMOutp...

[View in documentation](modeling_markuplm.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 3

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     MaskedLMOutput,     QuestionAnsweringModelOu...

[View in documentation](modeling_markuplm.py_docs.md)

### `BertForQuestionAnswering`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertForQuestionAnswering.__init__ with bert->markuplm, Bert->MarkupLM     ...

[View in documentation](modeling_markuplm.py_docs.md)

### `BertForSequenceClassification`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertForSequenceClassification.__init__ with bert->markuplm, Bert->MarkupLM     ...

[View in documentation](modeling_markuplm.py_docs.md)

### `BertForTokenClassification`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertForTokenClassification.__init__ with bert->markuplm, Bert->MarkupLM     ...

[View in documentation](modeling_markuplm.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate class MarkupLMIntermediate(nn.Module):     def __...

[View in documentation](modeling_markuplm.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput with Bert->MarkupLM class MarkupLMOutput(nn.Modul...

[View in documentation](modeling_markuplm.py_docs.md)

### `BertPooler`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPooler class MarkupLMPooler(nn.Module):     def __init__...

[View in documentation](modeling_markuplm.py_docs.md)

### `BertPredictionHeadTransform`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPredictionHeadTransform with Bert->MarkupLM class MarkupLMPredictionHeadT...

[View in documentation](modeling_markuplm.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->MarkupLM class MarkupLMSelfOutput(nn.M...

[View in documentation](modeling_markuplm.py_docs.md)

### `Callable`

Occurrences: 2

Context: ... model."""  import os from collections.abc import Callable from typing import Optional, Union  import torch ...

[View in documentation](modeling_markuplm.py_docs.md)

### `ClapText`

Occurrences: 1

Context: ...ls.clap.modeling_clap.ClapTextModel.__init__ with ClapText->MarkupLM     def __init__(self, config, add_pool...

[View in documentation](modeling_markuplm.py_docs.md)

### `ClapTextModel`

Occurrences: 1

Context: ...opied from transformers.models.clap.modeling_clap.ClapTextModel.__init__ with ClapText->MarkupLM     def __init__...

[View in documentation](modeling_markuplm.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 4

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_markuplm.py_docs.md)

### `FloatTensor`

Occurrences: 6

Context: ...ch.Tensor,         attention_mask: Optional[torch.FloatTensor] = None,         output_attentions: Optional[bool...

[View in documentation](modeling_markuplm.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_markuplm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... # Copyright 2022 Microsoft Research Asia and the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_markuplm.py_docs.md)

### `LayerNorm`

Occurrences: 12

Context: ...ype_vocab_size, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_markuplm.py_docs.md)

### `LongTensor`

Occurrences: 15

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         xpath_tags_seq: Optional[torch.L...

[View in documentation](modeling_markuplm.py_docs.md)

### `MarkupLMAttention`

Occurrences: 2

Context: ...AlignTextAttention with AlignText->MarkupLM class MarkupLMAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_markuplm.py_docs.md)

### `MarkupLMConfig`

Occurrences: 2

Context: ...uple, logging from .configuration_markuplm import MarkupLMConfig   logger = logging.get_logger(__name__)   class X...

[View in documentation](modeling_markuplm.py_docs.md)

### `MarkupLMEmbeddings`

Occurrences: 2

Context: ...ings))))          return xpath_embeddings   class MarkupLMEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_markuplm.py_docs.md)

### `MarkupLMEncoder`

Occurrences: 2

Context: ...n.AlignTextEncoder with AlignText->MarkupLM class MarkupLMEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_markuplm.py_docs.md)

### `MarkupLMForQuestionAnswering`

Occurrences: 4

Context: ...uts.attentions,         )   @auto_docstring class MarkupLMForQuestionAnswering(MarkupLMPreTrainedModel):     # Copied from trans...

[View in documentation](modeling_markuplm.py_docs.md)

### `MarkupLMForSequenceClassification`

Occurrences: 2

Context: ...oled output) e.g. for GLUE tasks.     """ ) class MarkupLMForSequenceClassification(MarkupLMPreTrainedModel):     # Copied from trans...

[View in documentation](modeling_markuplm.py_docs.md)

### `MarkupLMForTokenClassification`

Occurrences: 2

Context: ...oken_classification` head on top.     """ ) class MarkupLMForTokenClassification(MarkupLMPreTrainedModel):     # Copied from trans...

[View in documentation](modeling_markuplm.py_docs.md)

### `MarkupLMIntermediate`

Occurrences: 2

Context: ....models.bert.modeling_bert.BertIntermediate class MarkupLMIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_markuplm.py_docs.md)

### `MarkupLMLMPredictionHead`

Occurrences: 3

Context: ...rt.BertLMPredictionHead with Bert->MarkupLM class MarkupLMLMPredictionHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_markuplm.py_docs.md)

### `MarkupLMLayer`

Occurrences: 2

Context: ...ign.AlignTextLayer with AlignText->MarkupLM class MarkupLMLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_markuplm.py_docs.md)

### `MarkupLMModel`

Occurrences: 7

Context: ...h, *model_args, **kwargs)   @auto_docstring class MarkupLMModel(MarkupLMPreTrainedModel):     # Copied from trans...

[View in documentation](modeling_markuplm.py_docs.md)

### `MarkupLMOnlyMLMHead`

Occurrences: 1

Context: ...ng_bert.BertOnlyMLMHead with Bert->MarkupLM class MarkupLMOnlyMLMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_markuplm.py_docs.md)

### `MarkupLMOutput`

Occurrences: 2

Context: ...odeling_bert.BertOutput with Bert->MarkupLM class MarkupLMOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_markuplm.py_docs.md)

### `MarkupLMPooler`

Occurrences: 2

Context: ...ormers.models.bert.modeling_bert.BertPooler class MarkupLMPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_markuplm.py_docs.md)

### `MarkupLMPreTrainedModel`

Occurrences: 6

Context: ...elf_attentions,         )   @auto_docstring class MarkupLMPreTrainedModel(PreTrainedModel):     config: MarkupLMConfig     ...

[View in documentation](modeling_markuplm.py_docs.md)

### `MarkupLMPredictionHeadTransform`

Occurrences: 2

Context: ...PredictionHeadTransform with Bert->MarkupLM class MarkupLMPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_markuplm.py_docs.md)

### `MarkupLMSelfAttention`

Occurrences: 2

Context: ...nTextSelfAttention with AlignText->MarkupLM class MarkupLMSelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_markuplm.py_docs.md)

### `MarkupLMSelfOutput`

Occurrences: 2

Context: ...ing_bert.BertSelfOutput with Bert->MarkupLM class MarkupLMSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_markuplm.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...size)          self.xpath_tag_sub_embeddings = nn.ModuleList(             [                 nn.Embedding(confi...

[View in documentation](modeling_markuplm.py_docs.md)

### `Optional`

Occurrences: 57

Context: ...ollections.abc import Callable from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_markuplm.py_docs.md)

### `PathLike`

Occurrences: 1

Context: ...rained_model_name_or_path: Optional[Union[str, os.PathLike]], *model_args, **kwargs):         return super()...

[View in documentation](modeling_markuplm.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_markuplm.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch MarkupLM model."""  import os from collections.ab...

[View in documentation](modeling_markuplm.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...seModelOutputWithPooling,     MaskedLMOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_markuplm.py_docs.md)

### `RobertaEmbeddings`

Occurrences: 2

Context: ...from transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_inputs_embeds     def cr...

[View in documentation](modeling_markuplm.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...edLMOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_markuplm.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 2

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_markuplm.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_markuplm.py_docs.md)

### `XPathEmbeddings`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class XPathEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_markuplm.py_docs.md)

### `__init__`

Occurrences: 38

Context: ...ts info can be covered by xpath.     """      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_markuplm.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...prefix = "markuplm"      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_markuplm.py_docs.md)

### `add_pooling_layer`

Occurrences: 5

Context: ...ClapText->MarkupLM     def __init__(self, config, add_pooling_layer=True):         r"""         add_pooling_layer (bo...

[View in documentation](modeling_markuplm.py_docs.md)

### `all_head_size`

Occurrences: 4

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_markuplm.py_docs.md)

### `all_hidden_states`

Occurrences: 6

Context: ...on[tuple[torch.Tensor], BaseModelOutput]:         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_markuplm.py_docs.md)

### `all_self_attentions`

Occurrences: 4

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_markuplm.py_docs.md)

### `answer_end_index`

Occurrences: 2

Context: ...index = outputs.start_logits.argmax()         >>> answer_end_index = outputs.end_logits.argmax()          >>> predic...

[View in documentation](modeling_markuplm.py_docs.md)

### `answer_start_index`

Occurrences: 2

Context: ... ...     outputs = model(**encoding)          >>> answer_start_index = outputs.start_logits.argmax()         >>> answe...

[View in documentation](modeling_markuplm.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...ONS, PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import auto_docstring, can_return_t...

[View in documentation](modeling_markuplm.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...config.attention_probs_dropout_prob)         self.attention_dropout = config.attention_probs_dropout_prob         sel...

[View in documentation](modeling_markuplm.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_markuplm.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...ates).view(hidden_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_markuplm.py_docs.md)

### `attention_mask`

Occurrences: 28

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: float,     ...

[View in documentation](modeling_markuplm.py_docs.md)

### `attention_output`

Occurrences: 7

Context: ...tentions,             **kwargs,         )         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_markuplm.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 2

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)         self.attention_dropout = config.attentio...

[View in documentation](modeling_markuplm.py_docs.md)

### `attn_output`

Occurrences: 9

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_markuplm.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...t,     dropout: float = 0.0,     **kwargs, ):     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_markuplm.py_docs.md)

### `auto_docstring`

Occurrences: 10

Context: ...rt apply_chunking_to_forward from ...utils import auto_docstring, can_return_tuple, logging from .configuration_ma...

[View in documentation](modeling_markuplm.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...(PreTrainedModel):     config: MarkupLMConfig     base_model_prefix = "markuplm"      @torch.no_grad()     def _init_...

[View in documentation](modeling_markuplm.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...    xpath_tags_seq (`torch.LongTensor` of shape `(batch_size, sequence_length, config.max_depth)`, *optional*)...

[View in documentation](modeling_markuplm.py_docs.md)

### `can_return_tuple`

Occurrences: 6

Context: ...g_to_forward from ...utils import auto_docstring, can_return_tuple, logging from .configuration_markuplm import Mark...

[View in documentation](modeling_markuplm.py_docs.md)

### `causal_mask`

Occurrences: 2

Context: ...caling     if attention_mask is not None:         causal_mask = attention_mask[:, :, :, : key.shape[-2]]       ...

[View in documentation](modeling_markuplm.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ... config):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_markuplm.py_docs.md)

### `classifier_dropout`

Occurrences: 8

Context: ...pLMModel(config, add_pooling_layer=False)         classifier_dropout = (             config.classifier_dropout if conf...

[View in documentation](modeling_markuplm.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...se. """PyTorch MarkupLM model."""  import os from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_markuplm.py_docs.md)

### `configuration_markuplm`

Occurrences: 1

Context: ...t auto_docstring, can_return_tuple, logging from .configuration_markuplm import MarkupLMConfig   logger = logging.get_logg...

[View in documentation](modeling_markuplm.py_docs.md)

### `create_position_ids_from_input_ids`

Occurrences: 3

Context: ...models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_ids     def create_position_ids_from_input_ids(input_...

[View in documentation](modeling_markuplm.py_docs.md)

### `create_position_ids_from_inputs_embeds`

Occurrences: 3

Context: ...models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_inputs_embeds     def create_position_ids_from_inputs_embeds(in...

[View in documentation](modeling_markuplm.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...puts.attentions,         )   @auto_docstring(     custom_intro="""     MarkupLM Model with a `token_classificati...

[View in documentation](modeling_markuplm.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...ied from transformers.models.align.modeling_align.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_markuplm.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ....0 - extended_attention_mask) * -10000.0          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_markuplm.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_markuplm.py_docs.md)

### `encoder_outputs`

Occurrences: 4

Context: ...   inputs_embeds=inputs_embeds,         )         encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_markuplm.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...s.argmax()         >>> answer_end_index = outputs.end_logits.argmax()          >>> predict_answer_tokens = enc...

[View in documentation](modeling_markuplm.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_markuplm.py_docs.md)

### `end_positions`

Occurrences: 7

Context: ...positions: Optional[torch.Tensor] = None,         end_positions: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_markuplm.py_docs.md)

### `extended_attention_mask`

Occurrences: 6

Context: ..._shape, dtype=torch.long, device=device)          extended_attention_mask = attention_mask.unsqueeze(1).unsqueeze(2)       ...

[View in documentation](modeling_markuplm.py_docs.md)

### `fairseq`

Occurrences: 1

Context: ...ymbols         are ignored. This is modified from fairseq's `utils.make_positions`.          Args:         ...

[View in documentation](modeling_markuplm.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_markuplm.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_markuplm.py_docs.md)

### `forward`

Occurrences: 17

Context: ...(self.max_depth)             ]         )      def forward(self, xpath_tags_seq=None, xpath_subs_seq=None): ...

[View in documentation](modeling_markuplm.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...nit.zeros_(module.bias)      @classmethod     def from_pretrained(cls, pretrained_model_name_or_path: Optional[Unio...

[View in documentation](modeling_markuplm.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_markuplm.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...markuplm import MarkupLMConfig   logger = logging.get_logger(__name__)   class XPathEmbeddings(nn.Module):    ...

[View in documentation](modeling_markuplm.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      @can_return_tuple     def forward(  ...

[View in documentation](modeling_markuplm.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_markuplm.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 6

Context: ...n_size)          self.dropout = nn.Dropout(config.hidden_dropout_prob)          self.activation = nn.ReLU()         sel...

[View in documentation](modeling_markuplm.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.attention_head_size)   ...

[View in documentation](modeling_markuplm.py_docs.md)

### `hidden_size`

Occurrences: 30

Context: ...g.xpath_unit_hidden_size * self.max_depth, config.hidden_size)          self.dropout = nn.Dropout(config.hidden...

[View in documentation](modeling_markuplm.py_docs.md)

### `hidden_states`

Occurrences: 64

Context: ...onfig.hidden_dropout_prob)      def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> tor...

[View in documentation](modeling_markuplm.py_docs.md)

### `html_string`

Occurrences: 6

Context: ...retrained("microsoft/markuplm-base")          >>> html_string = "<html> <head> <title>Page Title</title> </head...

[View in documentation](modeling_markuplm.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_markuplm.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_markuplm.py_docs.md)

### `incremental_indices`

Occurrences: 2

Context: ...   mask = input_ids.ne(padding_idx).int()         incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past...

[View in documentation](modeling_markuplm.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_markuplm.py_docs.md)

### `input_ids`

Occurrences: 28

Context: ...ut_ids     def create_position_ids_from_input_ids(input_ids, padding_idx, past_key_values_length=0):         ...

[View in documentation](modeling_markuplm.py_docs.md)

### `input_shape`

Occurrences: 15

Context: ...        Returns: torch.Tensor         """         input_shape = inputs_embeds.size()[:-1]         sequence_leng...

[View in documentation](modeling_markuplm.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_markuplm.py_docs.md)

### `inputs_embeds`

Occurrences: 29

Context: ...ds     def create_position_ids_from_inputs_embeds(inputs_embeds, padding_idx):         """         We are provide...

[View in documentation](modeling_markuplm.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_markuplm.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_markuplm.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_markuplm.py_docs.md)

### `key_states`

Occurrences: 2

Context: ...tates).view(hidden_shape).transpose(1, 2)         key_states = self.key(hidden_states).view(hidden_shape).tran...

[View in documentation](modeling_markuplm.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...es,)          return BaseModelOutput(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_markuplm.py_docs.md)

### `last_hidden_states`

Occurrences: 2

Context: ...      >>> outputs = model(**encoding)         >>> last_hidden_states = outputs.last_hidden_state         >>> list(last...

[View in documentation](modeling_markuplm.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...() if output_attentions else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_markuplm.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_markuplm.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...attentions if we output attention weights         layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_markuplm.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(                 hidden_states=hid...

[View in documentation](modeling_markuplm.py_docs.md)

### `loss_fct`

Occurrences: 12

Context: ...d_positions.clamp_(0, ignored_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)   ...

[View in documentation](modeling_markuplm.py_docs.md)

### `make_positions`

Occurrences: 1

Context: ...e ignored. This is modified from fairseq's `utils.make_positions`.          Args:             x: torch.Tensor x:  ...

[View in documentation](modeling_markuplm.py_docs.md)

### `max_depth`

Occurrences: 27

Context: ... config):         super().__init__()         self.max_depth = config.max_depth          self.xpath_unitseq2_e...

[View in documentation](modeling_markuplm.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)          self.max_depth = co...

[View in documentation](modeling_markuplm.py_docs.md)

### `max_xpath_subs_unit_embeddings`

Occurrences: 1

Context: ...            [                 nn.Embedding(config.max_xpath_subs_unit_embeddings, config.xpath_unit_hidden_size)                 f...

[View in documentation](modeling_markuplm.py_docs.md)

### `max_xpath_tag_unit_embeddings`

Occurrences: 1

Context: ...            [                 nn.Embedding(config.max_xpath_tag_unit_embeddings, config.xpath_unit_hidden_size)                 f...

[View in documentation](modeling_markuplm.py_docs.md)

### `model_args`

Occurrences: 2

Context: ...name_or_path: Optional[Union[str, os.PathLike]], *model_args, **kwargs):         return super().from_pretraine...

[View in documentation](modeling_markuplm.py_docs.md)

### `modeling_align`

Occurrences: 5

Context: ..._scores   # Copied from transformers.models.align.modeling_align.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_markuplm.py_docs.md)

### `modeling_bert`

Occurrences: 10

Context: ...beddings   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->MarkupLM class MarkupLM...

[View in documentation](modeling_markuplm.py_docs.md)

### `modeling_clap`

Occurrences: 1

Context: ...odel):     # Copied from transformers.models.clap.modeling_clap.ClapTextModel.__init__ with ClapText->MarkupLM   ...

[View in documentation](modeling_markuplm.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_markuplm.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_markuplm.py_docs.md)

### `modeling_roberta`

Occurrences: 2

Context: ...hod     # Copied from transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_inputs...

[View in documentation](modeling_markuplm.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_markuplm.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_markuplm.py_docs.md)

### `no_grad`

Occurrences: 4

Context: ...ig     base_model_prefix = "markuplm"      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_markuplm.py_docs.md)

### `node_labels`

Occurrences: 3

Context: ...an", "/html/body/div/li[1]/div/span"]         >>> node_labels = [1, 2]         >>> encoding = processor(nodes=n...

[View in documentation](modeling_markuplm.py_docs.md)

### `node_type_size`

Occurrences: 1

Context: ...fier(sequence_output)  # (batch_size, seq_length, node_type_size)          loss = None         if labels is not No...

[View in documentation](modeling_markuplm.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_markuplm.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...List([MarkupLMLayer(config) for i in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_markuplm.py_docs.md)

### `num_labels`

Occurrences: 20

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels          self.markuplm = Mark...

[View in documentation](modeling_markuplm.py_docs.md)

### `output_attentions`

Occurrences: 29

Context: ...mask: Optional[torch.FloatTensor] = None,         output_attentions: Optional[bool] = False,         **kwargs,     ) ...

[View in documentation](modeling_markuplm.py_docs.md)

### `output_hidden_states`

Occurrences: 20

Context: ...utput_attentions: Optional[bool] = False,         output_hidden_states: Optional[bool] = False,         return_dict: Opt...

[View in documentation](modeling_markuplm.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_markuplm.py_docs.md)

### `padding_idx`

Occurrences: 13

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_markuplm.py_docs.md)

### `parse_html`

Occurrences: 1

Context: ...("microsoft/markuplm-base")         >>> processor.parse_html = False         >>> model = AutoModelForTokenClas...

[View in documentation](modeling_markuplm.py_docs.md)

### `past_key_values_length`

Occurrences: 2

Context: ...sition_ids_from_input_ids(input_ids, padding_idx, past_key_values_length=0):         """         Replace non-padding symbo...

[View in documentation](modeling_markuplm.py_docs.md)

### `pooled_output`

Occurrences: 10

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_markuplm.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_markuplm.py_docs.md)

### `position_embeddings`

Occurrences: 5

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_markuplm.py_docs.md)

### `position_ids`

Occurrences: 20

Context: ...prob)          self.register_buffer(             "position_ids", torch.arange(config.max_position_embeddings).ex...

[View in documentation](modeling_markuplm.py_docs.md)

### `post_init`

Occurrences: 4

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_markuplm.py_docs.md)

### `predict_answer_tokens`

Occurrences: 2

Context: ..._index = outputs.end_logits.argmax()          >>> predict_answer_tokens = encoding.input_ids[0, answer_start_index : answ...

[View in documentation](modeling_markuplm.py_docs.md)

### `prediction_scores`

Occurrences: 5

Context: ...ce_output: torch.Tensor) -> torch.Tensor:         prediction_scores = self.predictions(sequence_output)         retur...

[View in documentation](modeling_markuplm.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 2

Context: ...s)      @classmethod     def from_pretrained(cls, pretrained_model_name_or_path: Optional[Union[str, os.PathLike]], *model_args, ...

[View in documentation](modeling_markuplm.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_markuplm.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_markuplm.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...del(config, add_pooling_layer=False)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_markuplm.py_docs.md)

### `query_states`

Occurrences: 2

Context: ...put_shape, -1, self.attention_head_size)          query_states = self.query(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_markuplm.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...Dropout(config.hidden_dropout_prob)          self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_markuplm.py_docs.md)

### `return_dict`

Occurrences: 21

Context: ...ut_hidden_states: Optional[bool] = False,         return_dict: Optional[bool] = True,         **kwargs,     ) -...

[View in documentation](modeling_markuplm.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...>"          >>> encoding = processor(html_string, return_tensors="pt")          >>> outputs = model(**encoding)   ...

[View in documentation](modeling_markuplm.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...  **kwargs,     ) -> tuple[torch.Tensor]:         self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_markuplm.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...  **kwargs,     ) -> tuple[torch.Tensor]:         self_outputs = self.self(             hidden_states,          ...

[View in documentation](modeling_markuplm.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = MarkupLMAttention(co...

[View in documentation](modeling_markuplm.py_docs.md)

### `seq_length`

Occurrences: 1

Context: ... self.classifier(sequence_output)  # (batch_size, seq_length, node_type_size)          loss = None         if ...

[View in documentation](modeling_markuplm.py_docs.md)

### `sequence_length`

Occurrences: 11

Context: ...  input_shape = inputs_embeds.size()[:-1]         sequence_length = input_shape[1]          position_ids = torch.ar...

[View in documentation](modeling_markuplm.py_docs.md)

### `sequence_output`

Occurrences: 9

Context: ...LMLMPredictionHead(config)      def forward(self, sequence_output: torch.Tensor) -> torch.Tensor:         predictio...

[View in documentation](modeling_markuplm.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_markuplm.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_markuplm.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...coding)          >>> answer_start_index = outputs.start_logits.argmax()         >>> answer_end_index = outputs.e...

[View in documentation](modeling_markuplm.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_markuplm.py_docs.md)

### `start_positions`

Occurrences: 7

Context: ...ts_embeds: Optional[torch.Tensor] = None,         start_positions: Optional[torch.Tensor] = None,         end_posit...

[View in documentation](modeling_markuplm.py_docs.md)

### `subs_pad_id`

Occurrences: 1

Context: ...is None:             xpath_subs_seq = self.config.subs_pad_id * torch.ones(                 tuple(list(input_sh...

[View in documentation](modeling_markuplm.py_docs.md)

### `tag_pad_id`

Occurrences: 1

Context: ...is None:             xpath_tags_seq = self.config.tag_pad_id * torch.ones(                 tuple(list(input_sh...

[View in documentation](modeling_markuplm.py_docs.md)

### `token_classification`

Occurrences: 1

Context: ...(     custom_intro="""     MarkupLM Model with a `token_classification` head on top.     """ ) class MarkupLMForTokenCla...

[View in documentation](modeling_markuplm.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_markuplm.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...mbeddings = XPathEmbeddings(config)          self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_markuplm.py_docs.md)

### `token_type_ids`

Occurrences: 18

Context: ...gs_seq=None,         xpath_subs_seq=None,         token_type_ids=None,         position_ids=None,         inputs_e...

[View in documentation](modeling_markuplm.py_docs.md)

### `torch`

Occurrences: 110

Context: ...llable from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_markuplm.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_markuplm.py_docs.md)

### `total_loss`

Occurrences: 3

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_markuplm.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_markuplm.py_docs.md)

### `transformers`

Occurrences: 22

Context: ...dx         )      @staticmethod     # Copied from transformers.models.roberta.modeling_roberta.RobertaEmbeddings...

[View in documentation](modeling_markuplm.py_docs.md)

### `transformers.models.align.modeling_align.AlignTextAttention`

Occurrences: 1

Context: ...n_output,)         return outputs   # Copied from transformers.models.align.modeling_align.AlignTextAttention with AlignText->MarkupLM class MarkupLMAttention(...

[View in documentation](modeling_markuplm.py_docs.md)

### `transformers.models.align.modeling_align.AlignTextEncoder`

Occurrences: 1

Context: ...tput)         return layer_output   # Copied from transformers.models.align.modeling_align.AlignTextEncoder with AlignText->MarkupLM class MarkupLMEncoder(nn...

[View in documentation](modeling_markuplm.py_docs.md)

### `transformers.models.align.modeling_align.AlignTextLayer`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.align.modeling_align.AlignTextLayer with AlignText->MarkupLM class MarkupLMLayer(Grad...

[View in documentation](modeling_markuplm.py_docs.md)

### `transformers.models.align.modeling_align.AlignTextSelfAttention`

Occurrences: 1

Context: ... return attn_output, attn_weights   # Copied from transformers.models.align.modeling_align.AlignTextSelfAttention with AlignText->MarkupLM class MarkupLMSelfAttent...

[View in documentation](modeling_markuplm.py_docs.md)

### `transformers.models.align.modeling_align.eager_attention_forward`

Occurrences: 1

Context: ...         return prediction_scores   # Copied from transformers.models.align.modeling_align.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_markuplm.py_docs.md)

### `transformers.models.bert.modeling_bert.BertForQuestionAnswering.__init__`

Occurrences: 1

Context: ...ering(MarkupLMPreTrainedModel):     # Copied from transformers.models.bert.modeling_bert.BertForQuestionAnswering.__init__ with bert->markuplm, Bert->MarkupLM     def __ini...

[View in documentation](modeling_markuplm.py_docs.md)

### `transformers.models.bert.modeling_bert.BertForSequenceClassification.__init__`

Occurrences: 1

Context: ...ation(MarkupLMPreTrainedModel):     # Copied from transformers.models.bert.modeling_bert.BertForSequenceClassification.__init__ with bert->markuplm, Bert->MarkupLM     def __ini...

[View in documentation](modeling_markuplm.py_docs.md)

### `transformers.models.bert.modeling_bert.BertForTokenClassification.__init__`

Occurrences: 1

Context: ...ation(MarkupLMPreTrainedModel):     # Copied from transformers.models.bert.modeling_bert.BertForTokenClassification.__init__ with bert->markuplm, Bert->MarkupLM     def __ini...

[View in documentation](modeling_markuplm.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...sor)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertIntermediate class MarkupLMIntermediate(nn.Module):     def __...

[View in documentation](modeling_markuplm.py_docs.md)

### `transformers.models.bert.modeling_bert.BertLMPredictionHead`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertLMPredictionHead with Bert->MarkupLM class MarkupLMLMPredictionHea...

[View in documentation](modeling_markuplm.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOnlyMLMHead`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOnlyMLMHead with Bert->MarkupLM class MarkupLMOnlyMLMHead(nn....

[View in documentation](modeling_markuplm.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput with Bert->MarkupLM class MarkupLMOutput(nn.Modul...

[View in documentation](modeling_markuplm.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPooler`

Occurrences: 1

Context: ...sor)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertPooler class MarkupLMPooler(nn.Module):     def __init__...

[View in documentation](modeling_markuplm.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPredictionHeadTransform`

Occurrences: 1

Context: ...put)         return pooled_output   # Copied from transformers.models.bert.modeling_bert.BertPredictionHeadTransform with Bert->MarkupLM class MarkupLMPredictionHeadT...

[View in documentation](modeling_markuplm.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfOutput`

Occurrences: 1

Context: ...ddings)         return embeddings   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->MarkupLM class MarkupLMSelfOutput(nn.M...

[View in documentation](modeling_markuplm.py_docs.md)

### `transformers.models.clap.modeling_clap.ClapTextModel.__init__`

Occurrences: 1

Context: ...Model(MarkupLMPreTrainedModel):     # Copied from transformers.models.clap.modeling_clap.ClapTextModel.__init__ with ClapText->MarkupLM     def __init__(self, co...

[View in documentation](modeling_markuplm.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_ids`

Occurrences: 1

Context: ...input_shape)      @staticmethod     # Copied from transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_input_ids     def create_position_ids_from_input_ids(input_...

[View in documentation](modeling_markuplm.py_docs.md)

### `transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_inputs_embeds`

Occurrences: 1

Context: ...dx         )      @staticmethod     # Copied from transformers.models.roberta.modeling_roberta.RobertaEmbeddings.create_position_ids_from_inputs_embeds     def create_position_ids_from_inputs_embeds(in...

[View in documentation](modeling_markuplm.py_docs.md)

### `type_as`

Occurrences: 1

Context: ... incremental_indices = (torch.cumsum(mask, dim=1).type_as(mask) + past_key_values_length) * mask         re...

[View in documentation](modeling_markuplm.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_markuplm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...port os from collections.abc import Callable from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_markuplm.py_docs.md)

### `use_return_dict`

Occurrences: 4

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_markuplm.py_docs.md)

### `value_states`

Occurrences: 2

Context: ...tates).view(hidden_shape).transpose(1, 2)         value_states = self.value(hidden_states).view(hidden_shape).tr...

[View in documentation](modeling_markuplm.py_docs.md)

### `vocab_size`

Occurrences: 3

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_markuplm.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_markuplm.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_markuplm.py_docs.md)

### `word_embeddings`

Occurrences: 4

Context: ...nit__()         self.config = config         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_markuplm.py_docs.md)

### `words_embeddings`

Occurrences: 2

Context: ...=torch.long, device=device             )          words_embeddings = inputs_embeds         position_embeddings = sel...

[View in documentation](modeling_markuplm.py_docs.md)

### `xpath`

Occurrences: 3

Context: ...(nn.Module):     """Construct the embeddings from xpath tags and subscripts.      We drop tree-id in this...

[View in documentation](modeling_markuplm.py_docs.md)

### `xpath_embeddings`

Occurrences: 8

Context: ...torch.cat(xpath_subs_embeddings, dim=-1)          xpath_embeddings = xpath_tags_embeddings + xpath_subs_embeddings  ...

[View in documentation](modeling_markuplm.py_docs.md)

### `xpath_subs_embeddings`

Occurrences: 5

Context: ...None):         xpath_tags_embeddings = []         xpath_subs_embeddings = []          for i in range(self.max_depth):    ...

[View in documentation](modeling_markuplm.py_docs.md)

### `xpath_subs_seq`

Occurrences: 22

Context: ...    )      def forward(self, xpath_tags_seq=None, xpath_subs_seq=None):         xpath_tags_embeddings = []        ...

[View in documentation](modeling_markuplm.py_docs.md)

### `xpath_subs_sub_embeddings`

Occurrences: 2

Context: ....max_depth)             ]         )          self.xpath_subs_sub_embeddings = nn.ModuleList(             [                 nn...

[View in documentation](modeling_markuplm.py_docs.md)

### `xpath_tag_sub_embeddings`

Occurrences: 2

Context: ...ig.hidden_size, config.hidden_size)          self.xpath_tag_sub_embeddings = nn.ModuleList(             [                 nn...

[View in documentation](modeling_markuplm.py_docs.md)

### `xpath_tags_embeddings`

Occurrences: 5

Context: ...path_tags_seq=None, xpath_subs_seq=None):         xpath_tags_embeddings = []         xpath_subs_embeddings = []          ...

[View in documentation](modeling_markuplm.py_docs.md)

### `xpath_tags_seq`

Occurrences: 22

Context: ...h)             ]         )      def forward(self, xpath_tags_seq=None, xpath_subs_seq=None):         xpath_tags_em...

[View in documentation](modeling_markuplm.py_docs.md)

### `xpath_unit_hidden_size`

Occurrences: 4

Context: ...self.xpath_unitseq2_embeddings = nn.Linear(config.xpath_unit_hidden_size * self.max_depth, config.hidden_size)          se...

[View in documentation](modeling_markuplm.py_docs.md)

