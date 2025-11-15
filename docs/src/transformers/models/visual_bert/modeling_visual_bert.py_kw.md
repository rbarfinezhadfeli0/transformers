# Keywords: modeling_visual_bert.py

**File**: `src/transformers/models/visual_bert/modeling_visual_bert.py`
**Keywords extracted**: 229

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_visual_bert.py_docs.md)

### `AutoTokenizer`

Occurrences: 13

Context: ...gs of the image.         from transformers import AutoTokenizer, VisualBertModel         import torch          to...

[View in documentation](modeling_visual_bert.py_docs.md)

### `BaseModelOutput`

Occurrences: 2

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     MultipleChoi...

[View in documentation](modeling_visual_bert.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 3

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     MultipleChoiceModelOutput,     SequenceClass...

[View in documentation](modeling_visual_bert.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->VisualBert class VisualBertIntermediat...

[View in documentation](modeling_visual_bert.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput with Bert->VisualBert class VisualBertOutput(nn.M...

[View in documentation](modeling_visual_bert.py_docs.md)

### `BertPooler`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPooler with Bert->VisualBert class VisualBertPooler(nn.M...

[View in documentation](modeling_visual_bert.py_docs.md)

### `BertPreTrainingHeads`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPreTrainingHeads with Bert->VisualBert class VisualBertPreTraining...

[View in documentation](modeling_visual_bert.py_docs.md)

### `BertPredictionHeadTransform`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPredictionHeadTransform with Bert->VisualBert class VisualBertPredictionH...

[View in documentation](modeling_visual_bert.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->VisualBert class VisualBertSelfOutput(...

[View in documentation](modeling_visual_bert.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 5

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss, KLDivLoss, LogSoftmax  from ... import initializ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `FloatTensor`

Occurrences: 33

Context: ...onal*, returned when `labels` is provided, `torch.FloatTensor` of shape `(1,)`):         Total loss as the sum ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_visual_bert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...f-8 # Copyright 2021 The UCLA NLP Authors and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_visual_bert.py_docs.md)

### `LayerNorm`

Occurrences: 13

Context: ...ype_vocab_size, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_visual_bert.py_docs.md)

### `LogSoftmax`

Occurrences: 3

Context: ...from torch.nn import CrossEntropyLoss, KLDivLoss, LogSoftmax  from ... import initialization as init from ...a...

[View in documentation](modeling_visual_bert.py_docs.md)

### `LongTensor`

Occurrences: 71

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         attention_mask: Optional[torch.L...

[View in documentation](modeling_visual_bert.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...rt apply_chunking_to_forward from ...utils import ModelOutput, auto_docstring, logging from .configuration_visu...

[View in documentation](modeling_visual_bert.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([VisualBertLayer(config) for _ in range(config.nu...

[View in documentation](modeling_visual_bert.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...eModelOutput,     BaseModelOutputWithPooling,     MultipleChoiceModelOutput,     SequenceClassifierOutput, ) from ...modeling...

[View in documentation](modeling_visual_bert.py_docs.md)

### `Optional`

Occurrences: 85

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_visual_bert.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_visual_bert.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_visual_bert.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch VisualBERT model."""  import math from dataclasse...

[View in documentation](modeling_visual_bert.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 7

Context: ...utWithPooling,     MultipleChoiceModelOutput,     SequenceClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `SoftMax`

Occurrences: 2

Context: ...ing head (scores for each vocabulary token before SoftMax).     seq_relationship_logits (`torch.FloatTensor...

[View in documentation](modeling_visual_bert.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...ual_embeds.size(1):                         raise ValueError(                             f"Visual position em...

[View in documentation](modeling_visual_bert.py_docs.md)

### `VisualBert`

Occurrences: 11

Context: ...dels.bert.modeling_bert.BertSelfOutput with Bert->VisualBert class VisualBertSelfOutput(nn.Module):     def __...

[View in documentation](modeling_visual_bert.py_docs.md)

### `VisualBertAttention`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class VisualBertAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `VisualBertConfig`

Occurrences: 2

Context: ...g, logging from .configuration_visual_bert import VisualBertConfig   logger = logging.get_logger(__name__)   class V...

[View in documentation](modeling_visual_bert.py_docs.md)

### `VisualBertEmbeddings`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class VisualBertEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `VisualBertEncoder`

Occurrences: 2

Context: ...ntion_output)         return layer_output   class VisualBertEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `VisualBertForMultipleChoice`

Occurrences: 4

Context: ...uts.attentions,         )   @auto_docstring class VisualBertForMultipleChoice(VisualBertPreTrainedModel):     def __init__(self...

[View in documentation](modeling_visual_bert.py_docs.md)

### `VisualBertForPreTraining`

Occurrences: 5

Context: ...string(     custom_intro="""     Output type of [`VisualBertForPreTraining`].     """ ) class VisualBertForPreTrainingOutput...

[View in documentation](modeling_visual_bert.py_docs.md)

### `VisualBertForPreTrainingOutput`

Occurrences: 3

Context: ... of [`VisualBertForPreTraining`].     """ ) class VisualBertForPreTrainingOutput(ModelOutput):     r"""     loss (*optional*, retu...

[View in documentation](modeling_visual_bert.py_docs.md)

### `VisualBertForQuestionAnswering`

Occurrences: 4

Context: ...f the pooled     output) for VQA.     """ ) class VisualBertForQuestionAnswering(VisualBertPreTrainedModel):     def __init__(self...

[View in documentation](modeling_visual_bert.py_docs.md)

### `VisualBertForRegionToPhraseAlignment`

Occurrences: 4

Context: ... e.g. for Flickr30 Entities task.     """ ) class VisualBertForRegionToPhraseAlignment(VisualBertPreTrainedModel):     _tied_weights_key...

[View in documentation](modeling_visual_bert.py_docs.md)

### `VisualBertForVisualReasoning`

Occurrences: 4

Context: ...ual Reasoning e.g. for NLVR task.     """ ) class VisualBertForVisualReasoning(VisualBertPreTrainedModel):     def __init__(self...

[View in documentation](modeling_visual_bert.py_docs.md)

### `VisualBertIntermediate`

Occurrences: 2

Context: ...bert.BertIntermediate with Bert->VisualBert class VisualBertIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `VisualBertLMPredictionHead`

Occurrences: 3

Context: ....BertLMPredictionHead with Bert->VisualBert class VisualBertLMPredictionHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `VisualBertLayer`

Occurrences: 4

Context: ...nput_tensor)         return hidden_states   class VisualBertLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_visual_bert.py_docs.md)

### `VisualBertModel`

Occurrences: 9

Context: ...kasz Kaiser and Illia Polosukhin.     """ ) class VisualBertModel(VisualBertPreTrainedModel):     def __init__(self...

[View in documentation](modeling_visual_bert.py_docs.md)

### `VisualBertOutput`

Occurrences: 2

Context: ...eling_bert.BertOutput with Bert->VisualBert class VisualBertOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `VisualBertPooler`

Occurrences: 2

Context: ...eling_bert.BertPooler with Bert->VisualBert class VisualBertPooler(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `VisualBertPreTrainedModel`

Occurrences: 8

Context: ...s, seq_relationship_score   @auto_docstring class VisualBertPreTrainedModel(PreTrainedModel):     config: VisualBertConfig   ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `VisualBertPreTrainingHeads`

Occurrences: 3

Context: ....BertPreTrainingHeads with Bert->VisualBert class VisualBertPreTrainingHeads(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `VisualBertPredictionHeadTransform`

Occurrences: 2

Context: ...edictionHeadTransform with Bert->VisualBert class VisualBertPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `VisualBertRegionToPhraseAttention`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class VisualBertRegionToPhraseAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `VisualBertSelfAttention`

Occurrences: 2

Context: ...out(embeddings)         return embeddings   class VisualBertSelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `VisualBertSelfAttentionModel`

Occurrences: 1

Context: ... attention mask is (precomputed for all layers in VisualBertSelfAttentionModel forward() function)             attention_scores ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `VisualBertSelfOutput`

Occurrences: 2

Context: ...g_bert.BertSelfOutput with Bert->VisualBert class VisualBertSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `__init__`

Occurrences: 38

Context: ...ype embeddings and visual embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights"...

[View in documentation](modeling_visual_bert.py_docs.md)

### `add_pooling_layer`

Occurrences: 3

Context: ...tPreTrainedModel):     def __init__(self, config, add_pooling_layer=True):         r"""         add_pooling_layer (bo...

[View in documentation](modeling_visual_bert.py_docs.md)

### `additional_layer`

Occurrences: 2

Context: ...     if self.bypass_transformer:             self.additional_layer = VisualBertLayer(config)          # Initialize w...

[View in documentation](modeling_visual_bert.py_docs.md)

### `alignment_number`

Occurrences: 8

Context: ...  # image_text_alignment = Batch x image_length x alignment_number.                 # Each element denotes the posit...

[View in documentation](modeling_visual_bert.py_docs.md)

### `all_head_size`

Occurrences: 9

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_visual_bert.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...s=False,         return_dict=True,     ):         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_visual_bert.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_visual_bert.py_docs.md)

### `attention_head_size`

Occurrences: 11

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_visual_bert.py_docs.md)

### `attention_mask`

Occurrences: 47

Context: ...ard(         self,         hidden_states,         attention_mask=None,         output_attentions=False,     ):    ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `attention_output`

Occurrences: 7

Context: ...             output_attentions,         )         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `attention_probs`

Occurrences: 5

Context: ...ze the attention scores to probabilities.         attention_probs = nn.functional.softmax(attention_scores, dim=-1)...

[View in documentation](modeling_visual_bert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 2

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)      def forward(         self,         hidden_s...

[View in documentation](modeling_visual_bert.py_docs.md)

### `attention_scores`

Occurrences: 14

Context: ...nd "key" to get the raw attention scores.         attention_scores = torch.matmul(query_layer, key_layer.transpose(-...

[View in documentation](modeling_visual_bert.py_docs.md)

### `auto_docstring`

Occurrences: 15

Context: ...king_to_forward from ...utils import ModelOutput, auto_docstring, logging from .configuration_visual_bert import V...

[View in documentation](modeling_visual_bert.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...reTrainedModel):     config: VisualBertConfig     base_model_prefix = "visual_bert"     input_modalities = ["image", ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `batch_size`

Occurrences: 49

Context: ...,         output_attentions=False,     ):         batch_size, seq_length, _ = hidden_states.shape         quer...

[View in documentation](modeling_visual_bert.py_docs.md)

### `bypass_transformer`

Occurrences: 4

Context: ...fig) if add_pooling_layer else None          self.bypass_transformer = config.bypass_transformer          if self.bypa...

[View in documentation](modeling_visual_bert.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ... config):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_visual_bert.py_docs.md)

### `combined_attention_mask`

Occurrences: 2

Context: ...        if visual_embeds is not None:             combined_attention_mask = torch.cat((attention_mask, visual_attention_mas...

[View in documentation](modeling_visual_bert.py_docs.md)

### `concatenated_input`

Occurrences: 2

Context: ... sequence_output = encoded_outputs[0]             concatenated_input = torch.cat((sequence_output, visual_embedding_ou...

[View in documentation](modeling_visual_bert.py_docs.md)

### `configuration_visual_bert`

Occurrences: 1

Context: ...import ModelOutput, auto_docstring, logging from .configuration_visual_bert import VisualBertConfig   logger = logging.get_lo...

[View in documentation](modeling_visual_bert.py_docs.md)

### `context_layer`

Occurrences: 8

Context: ...on_probs = self.dropout(attention_probs)          context_layer = torch.matmul(attention_probs, value_layer)     ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `custom_intro`

Occurrences: 6

Context: ...s_(module.bias)   @dataclass @auto_docstring(     custom_intro="""     Output type of [`VisualBertForPreTraining...

[View in documentation](modeling_visual_bert.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...RT model."""  import math from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ..."""PyTorch VisualBERT model."""  import math from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_visual_bert.py_docs.md)

### `embedding_output`

Occurrences: 4

Context: ... (batch_size, input_shape)             )          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_visual_bert.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `encoded_outputs`

Occurrences: 2

Context: ...ask[:, :, text_length, :text_length]              encoded_outputs = self.encoder(                 text_embedding_ou...

[View in documentation](modeling_visual_bert.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ... is not None else None          else:             encoder_outputs = self.encoder(                 embedding_output,...

[View in documentation](modeling_visual_bert.py_docs.md)

### `expanded_region_to_phrase_positions`

Occurrences: 2

Context: ...sitions = batch x selected position x dim         expanded_region_to_phrase_positions = region_to_phrase_position.unsqueeze(2).expand( ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `extended_attention_mask`

Occurrences: 5

Context: ...mask, visual_attention_mask), dim=-1)             extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(...

[View in documentation](modeling_visual_bert.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `first_token_tensor`

Occurrences: 2

Context: ...rresponding         # to the first token.         first_token_tensor = hidden_states[:, 0]         pooled_output = sel...

[View in documentation](modeling_visual_bert.py_docs.md)

### `forward`

Occurrences: 20

Context: ...isual_embedding_dim, config.hidden_size)      def forward(         self,         input_ids=None,         to...

[View in documentation](modeling_visual_bert.py_docs.md)

### `from`

Occurrences: 28

Context: ...nse. """PyTorch VisualBERT model."""  import math from dataclasses import dataclass from typing import O...

[View in documentation](modeling_visual_bert.py_docs.md)

### `from_pretrained`

Occurrences: 12

Context: ...  import torch          tokenizer = AutoTokenizer.from_pretrained("google-bert/bert-base-uncased")         model = ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `from_seq_length`

Occurrences: 1

Context: ... a self-attention mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case...

[View in documentation](modeling_visual_bert.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 2

Context: ...     extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(                 combined_attention_mask, (batch_...

[View in documentation](modeling_visual_bert.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_visual_bert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...l_bert import VisualBertConfig   logger = logging.get_logger(__name__)   class VisualBertEmbeddings(nn.Module)...

[View in documentation](modeling_visual_bert.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.cls.predictions.decode...

[View in documentation](modeling_visual_bert.py_docs.md)

### `get_visual_embeddings`

Occurrences: 12

Context: ...xample:          ```python         # Assumption: *get_visual_embeddings(image)* gets the visual embeddings of the image. ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_visual_bert.py_docs.md)

### `hidden_act`

Occurrences: 6

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_visual_bert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 7

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is...

[View in documentation](modeling_visual_bert.py_docs.md)

### `hidden_size`

Occurrences: 36

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.po...

[View in documentation](modeling_visual_bert.py_docs.md)

### `hidden_states`

Occurrences: 69

Context: ...out_prob)      def forward(         self,         hidden_states,         attention_mask=None,         output_atte...

[View in documentation](modeling_visual_bert.py_docs.md)

### `image_length`

Occurrences: 2

Context: ...                 # image_text_alignment = Batch x image_length x alignment_number.                 # Each elemen...

[View in documentation](modeling_visual_bert.py_docs.md)

### `image_text_alignment`

Occurrences: 32

Context: ...None,         visual_token_type_ids=None,         image_text_alignment=None,     ):         if input_ids is not None:   ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `image_text_alignment_mask`

Occurrences: 10

Context: ...ype = token_type_embeddings.dtype                 image_text_alignment_mask = (image_text_alignment != -1).long()            ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `index_to_gather`

Occurrences: 5

Context: ...   # Get the index of the last text token         index_to_gather = attention_mask.sum(1) - 2  # as in original cod...

[View in documentation](modeling_visual_bert.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...tropyLoss, KLDivLoss, LogSoftmax  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_visual_bert.py_docs.md)

### `initializer_range`

Occurrences: 1

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if hasattr(module, "bias") and modul...

[View in documentation](modeling_visual_bert.py_docs.md)

### `input_ids`

Occurrences: 42

Context: ...den_size)      def forward(         self,         input_ids=None,         token_type_ids=None,         positi...

[View in documentation](modeling_visual_bert.py_docs.md)

### `input_modalities`

Occurrences: 1

Context: ...tConfig     base_model_prefix = "visual_bert"     input_modalities = ["image", "text"]     supports_gradient_checkpo...

[View in documentation](modeling_visual_bert.py_docs.md)

### `input_shape`

Occurrences: 10

Context: ... ):         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_visual_bert.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_visual_bert.py_docs.md)

### `inputs_dict`

Occurrences: 3

Context: ..., padding=True)         # batch size is 1         inputs_dict = {k: v.unsqueeze(0) for k, v in encoding.items()...

[View in documentation](modeling_visual_bert.py_docs.md)

### `inputs_embeds`

Occurrences: 36

Context: ...type_ids=None,         position_ids=None,         inputs_embeds=None,         visual_embeds=None,         visual_...

[View in documentation](modeling_visual_bert.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_visual_bert.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `key_layer`

Occurrences: 4

Context: ...e)             .transpose(1, 2)         )         key_layer = (             self.key(hidden_states)          ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...    )         return BaseModelOutput(             last_hidden_state=hidden_states, hidden_states=all_hidden_states, a...

[View in documentation](modeling_visual_bert.py_docs.md)

### `last_hidden_states`

Occurrences: 1

Context: ...    )          outputs = model(**inputs)          last_hidden_states = outputs.last_hidden_state         ```"""       ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...() if output_attentions else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_visual_bert.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_visual_bert.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...ttentions if we output attention weights          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_visual_bert.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(hidden_states, attention_mask, out...

[View in documentation](modeling_visual_bert.py_docs.md)

### `log_softmax`

Occurrences: 4

Context: ...= nn.KLDivLoss(reduction="batchmean")             log_softmax = nn.LogSoftmax(dim=-1)             reshaped_logi...

[View in documentation](modeling_visual_bert.py_docs.md)

### `loss_fct`

Occurrences: 13

Context: ...nd sentence_image_labels is not None:             loss_fct = CrossEntropyLoss()             masked_lm_loss =...

[View in documentation](modeling_visual_bert.py_docs.md)

### `masked_lm_loss`

Occurrences: 2

Context: ...        loss_fct = CrossEntropyLoss()             masked_lm_loss = loss_fct(prediction_scores.view(-1, self.config...

[View in documentation](modeling_visual_bert.py_docs.md)

### `math`

Occurrences: 3

Context: ... License. """PyTorch VisualBERT model."""  import math from dataclasses import dataclass from typing imp...

[View in documentation](modeling_visual_bert.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...l_attention_mask,             }         )         max_length = inputs["input_ids"].shape[-1] + visual_embeds.s...

[View in documentation](modeling_visual_bert.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.hidden_size)         self.token_type_embe...

[View in documentation](modeling_visual_bert.py_docs.md)

### `modeling_bert`

Occurrences: 7

Context: ... outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->VisualBert class Visual...

[View in documentation](modeling_visual_bert.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_visual_bert.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_visual_bert.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...elOutput,     SequenceClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_visual_bert.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_visual_bert.py_docs.md)

### `new_embeddings`

Occurrences: 3

Context: ...ions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictions.decoder = new_embe...

[View in documentation](modeling_visual_bert.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_visual_bert.py_docs.md)

### `num_attention_heads`

Occurrences: 17

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `num_choices`

Occurrences: 9

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modeling_visual_bert.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...st([VisualBertLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `num_labels`

Occurrences: 9

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels          self.visual_bert = V...

[View in documentation](modeling_visual_bert.py_docs.md)

### `output_attentions`

Occurrences: 35

Context: ...dden_states,         attention_mask=None,         output_attentions=False,     ):         batch_size, seq_length, _ =...

[View in documentation](modeling_visual_bert.py_docs.md)

### `output_hidden_states`

Occurrences: 28

Context: ...sk=None,         output_attentions=False,         output_hidden_states=False,         return_dict=True,     ):         a...

[View in documentation](modeling_visual_bert.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_visual_bert.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_visual_bert.py_docs.md)

### `pooled_output`

Occurrences: 24

Context: ... first_token_tensor = hidden_states[:, 0]         pooled_output = self.dense(first_token_tensor)         pooled_o...

[View in documentation](modeling_visual_bert.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_visual_bert.py_docs.md)

### `position_embeddings`

Occurrences: 6

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_visual_bert.py_docs.md)

### `position_ids`

Occurrences: 32

Context: ...nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_visual_bert.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_visual_bert.py_docs.md)

### `prediction_logits`

Occurrences: 5

Context: ...age prediction         (classification) loss.     prediction_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_visual_bert.py_docs.md)

### `prediction_scores`

Occurrences: 7

Context: ...rd(self, sequence_output, pooled_output):         prediction_scores = self.predictions(sequence_output)         seq_r...

[View in documentation](modeling_visual_bert.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_visual_bert.py_docs.md)

### `query_layer`

Occurrences: 4

Context: ...size, seq_length, _ = hidden_states.shape         query_layer = (             self.query(hidden_states)        ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `region_to_phrase_position`

Occurrences: 13

Context: ...      return_dict: Optional[bool] = None,         region_to_phrase_position: Optional[torch.LongTensor] = None,         label...

[View in documentation](modeling_visual_bert.py_docs.md)

### `region_to_phrase_position_mask`

Occurrences: 2

Context: ... )          sequence_output = outputs[0]          region_to_phrase_position_mask = (region_to_phrase_position != -1).long()       ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_visual_bert.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ...  self.token_type_embeddings.weight.data.clone(), requires_grad=True             )             self.visual_positi...

[View in documentation](modeling_visual_bert.py_docs.md)

### `reshaped_logits`

Occurrences: 13

Context: ...         logits = self.cls(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_visual_bert.py_docs.md)

### `return_dict`

Occurrences: 46

Context: ...alse,         output_hidden_states=False,         return_dict=True,     ):         all_hidden_states = () if ou...

[View in documentation](modeling_visual_bert.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...ts = tokenizer("The capital of France is Paris.", return_tensors="pt")         visual_embeds = get_visual_embeddin...

[View in documentation](modeling_visual_bert.py_docs.md)

### `selected_position`

Occurrences: 1

Context: ...res.transpose(1,2))             # label = batch x selected_position x needed position             loss_fct = KLDivLos...

[View in documentation](modeling_visual_bert.py_docs.md)

### `selected_positions`

Occurrences: 3

Context: ...ize(1), sequence_output.size(2)         )         selected_positions = sequence_output.gather(1, expanded_region_to_ph...

[View in documentation](modeling_visual_bert.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...,         output_attentions=False,     ):         self_attention_outputs = self.attention(             hidden_states,     ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...,         output_attentions=False,     ):         self_outputs = self.self(             hidden_states,          ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `sentence_image_labels`

Occurrences: 7

Context: ...abels: Optional[torch.LongTensor] = None,         sentence_image_labels: Optional[torch.LongTensor] = None,     ) -> Unio...

[View in documentation](modeling_visual_bert.py_docs.md)

### `sentence_image_loss`

Occurrences: 2

Context: ....config.vocab_size), labels.view(-1))             sentence_image_loss = loss_fct(seq_relationship_score.view(-1, 2), se...

[View in documentation](modeling_visual_bert.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = VisualBertAttention(...

[View in documentation](modeling_visual_bert.py_docs.md)

### `seq_length`

Occurrences: 5

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_visual_bert.py_docs.md)

### `seq_relationship`

Occurrences: 2

Context: ...= VisualBertLMPredictionHead(config)         self.seq_relationship = nn.Linear(config.hidden_size, 2)      def forwa...

[View in documentation](modeling_visual_bert.py_docs.md)

### `seq_relationship_logits`

Occurrences: 5

Context: ...es for each vocabulary token before SoftMax).     seq_relationship_logits (`torch.FloatTensor` of shape `(batch_size, 2)`):...

[View in documentation](modeling_visual_bert.py_docs.md)

### `seq_relationship_score`

Occurrences: 6

Context: ...cores = self.predictions(sequence_output)         seq_relationship_score = self.seq_relationship(pooled_output)         re...

[View in documentation](modeling_visual_bert.py_docs.md)

### `sequence_length`

Occurrences: 5

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `sequence_output`

Occurrences: 20

Context: ...ear(config.hidden_size, 2)      def forward(self, sequence_output, pooled_output):         prediction_scores = self...

[View in documentation](modeling_visual_bert.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_visual_bert.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...     return self.cls.predictions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictio...

[View in documentation](modeling_visual_bert.py_docs.md)

### `special_visual_initialize`

Occurrences: 1

Context: ...mbeddings, config.hidden_size)          if config.special_visual_initialize:             self.visual_token_type_embeddings.we...

[View in documentation](modeling_visual_bert.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...ert"     input_modalities = ["image", "text"]     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_visual_bert.py_docs.md)

### `text_embedding_output`

Occurrences: 2

Context: ...      text_length = input_ids.size(1)             text_embedding_output = embedding_output[:, :text_length, :]           ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `text_extended_attention_mask`

Occurrences: 2

Context: ...embedding_output[:, text_length:, :]              text_extended_attention_mask = extended_attention_mask[:, :, text_length, :tex...

[View in documentation](modeling_visual_bert.py_docs.md)

### `text_length`

Occurrences: 5

Context: ...former and visual_embeds is not None:             text_length = input_ids.size(1)             text_embedding_ou...

[View in documentation](modeling_visual_bert.py_docs.md)

### `to_seq_length`

Occurrences: 1

Context: ... mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case we just need t...

[View in documentation](modeling_visual_bert.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings and visual embeddings."""      def __i...

[View in documentation](modeling_visual_bert.py_docs.md)

### `token_type_embeddings`

Occurrences: 6

Context: ...tion_embeddings, config.hidden_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_visual_bert.py_docs.md)

### `token_type_ids`

Occurrences: 27

Context: ...rd(         self,         input_ids=None,         token_type_ids=None,         position_ids=None,         inputs_e...

[View in documentation](modeling_visual_bert.py_docs.md)

### `torch`

Occurrences: 183

Context: ...aclass from typing import Optional, Union  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_visual_bert.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import CrossEntropyLoss, KLDivLoss, LogSoftmax  f...

[View in documentation](modeling_visual_bert.py_docs.md)

### `total_loss`

Occurrences: 6

Context: ...self.cls(sequence_output, pooled_output)          total_loss = None         if labels is not None and sentence...

[View in documentation](modeling_visual_bert.py_docs.md)

### `total_sequence_length`

Occurrences: 4

Context: ...labels (`torch.LongTensor` of shape `(batch_size, total_sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `total_size`

Occurrences: 3

Context: ..._dict          if labels is not None:             total_size = attention_mask.size(-1) + visual_attention_mask...

[View in documentation](modeling_visual_bert.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `transformers`

Occurrences: 13

Context: ...t_layer,)          return outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Ber...

[View in documentation](modeling_visual_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate with Bert->VisualBert class VisualBertIntermediat...

[View in documentation](modeling_visual_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertLMPredictionHead`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertLMPredictionHead with Bert->VisualBert class VisualBertLMPredictio...

[View in documentation](modeling_visual_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput with Bert->VisualBert class VisualBertOutput(nn.M...

[View in documentation](modeling_visual_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPooler`

Occurrences: 1

Context: ...ons=all_self_attentions         )   # Copied from transformers.models.bert.modeling_bert.BertPooler with Bert->VisualBert class VisualBertPooler(nn.M...

[View in documentation](modeling_visual_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPreTrainingHeads`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertPreTrainingHeads with Bert->VisualBert class VisualBertPreTraining...

[View in documentation](modeling_visual_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPredictionHeadTransform`

Occurrences: 1

Context: ...put)         return pooled_output   # Copied from transformers.models.bert.modeling_bert.BertPredictionHeadTransform with Bert->VisualBert class VisualBertPredictionH...

[View in documentation](modeling_visual_bert.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfOutput`

Occurrences: 1

Context: ...t_layer,)          return outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput with Bert->VisualBert class VisualBertSelfOutput(...

[View in documentation](modeling_visual_bert.py_docs.md)

### `type_vocab_size`

Occurrences: 2

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_visual_bert.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport math from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_visual_bert.py_docs.md)

### `use_return_dict`

Occurrences: 6

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_visual_bert.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...e)             .transpose(1, 2)         )         value_layer = (             self.value(hidden_states)        ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `visual_attention_mask`

Occurrences: 51

Context: ...beds: Optional[torch.FloatTensor] = None,         visual_attention_mask: Optional[torch.LongTensor] = None,         visua...

[View in documentation](modeling_visual_bert.py_docs.md)

### `visual_bert`

Occurrences: 13

Context: ...config: VisualBertConfig     base_model_prefix = "visual_bert"     input_modalities = ["image", "text"]     sup...

[View in documentation](modeling_visual_bert.py_docs.md)

### `visual_embedding_dim`

Occurrences: 8

Context: ...        self.visual_projection = nn.Linear(config.visual_embedding_dim, config.hidden_size)      def forward(         se...

[View in documentation](modeling_visual_bert.py_docs.md)

### `visual_embedding_output`

Occurrences: 2

Context: ... embedding_output[:, :text_length, :]             visual_embedding_output = embedding_output[:, text_length:, :]           ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `visual_embeddings`

Occurrences: 2

Context: ...tion_embeddings(visual_position_ids)              visual_embeddings = visual_embeds + visual_position_embeddings + vi...

[View in documentation](modeling_visual_bert.py_docs.md)

### `visual_embeds`

Occurrences: 86

Context: ...ion_ids=None,         inputs_embeds=None,         visual_embeds=None,         visual_token_type_ids=None,        ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `visual_feature`

Occurrences: 1

Context: ...           # scores = batch x selected position x visual_feature             # scores = selected_positions.bmm(vis...

[View in documentation](modeling_visual_bert.py_docs.md)

### `visual_feature_length`

Occurrences: 1

Context: ...e_positions)          # Visual Features = batch x visual_feature_length x dim         # This will need separate image and...

[View in documentation](modeling_visual_bert.py_docs.md)

### `visual_features`

Occurrences: 5

Context: ...ill need separate image and visual masks.         visual_features = sequence_output[:, attention_mask.size(1) :]   ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `visual_input_shape`

Occurrences: 3

Context: ...        if visual_embeds is not None:             visual_input_shape = visual_embeds.size()[:-1]          if attention...

[View in documentation](modeling_visual_bert.py_docs.md)

### `visual_position_embeddings`

Occurrences: 19

Context: ...type_vocab_size, config.hidden_size)         self.visual_position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_visual_bert.py_docs.md)

### `visual_position_ids`

Occurrences: 4

Context: ...ext_alignment_mask.unsqueeze(-1)                  visual_position_ids = torch.zeros(                     *visual_embeds...

[View in documentation](modeling_visual_bert.py_docs.md)

### `visual_projection`

Occurrences: 2

Context: ...), requires_grad=True             )          self.visual_projection = nn.Linear(config.visual_embedding_dim, config.h...

[View in documentation](modeling_visual_bert.py_docs.md)

### `visual_seq_length`

Occurrences: 25

Context: ...mbeds (`torch.FloatTensor` of shape `(batch_size, visual_seq_length, visual_embedding_dim)`, *optional*):            ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `visual_sequence_length`

Occurrences: 1

Context: ...or` of shape `(batch_size, total_sequence_length, visual_sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `visual_token_type_embeddings`

Occurrences: 5

Context: ...osition embedding for image features         self.visual_token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_visual_bert.py_docs.md)

### `visual_token_type_ids`

Occurrences: 56

Context: ..._embeds=None,         visual_embeds=None,         visual_token_type_ids=None,         image_text_alignment=None,     ):  ...

[View in documentation](modeling_visual_bert.py_docs.md)

### `vocab_size`

Occurrences: 8

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_visual_bert.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_visual_bert.py_docs.md)

### `word`

Occurrences: 2

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings and visual em...

[View in documentation](modeling_visual_bert.py_docs.md)

### `word_embeddings`

Occurrences: 6

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_visual_bert.py_docs.md)

