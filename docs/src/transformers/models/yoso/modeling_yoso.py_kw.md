# Keywords: modeling_yoso.py

**File**: `src/transformers/models/yoso/modeling_yoso.py`
**Keywords extracted**: 238

---

## Keyword Index

### `ACT2FN`

Occurrences: 4

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_yoso.py_docs.md)

### `AutoTokenizer`

Occurrences: 1

Context: ...ary.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_yoso.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_yoso.py_docs.md)

### `BaseModelOutputWithCrossAttentions`

Occurrences: 4

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutpu...

[View in documentation](modeling_yoso.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate class YosoIntermediate(nn.Module):     def __init...

[View in documentation](modeling_yoso.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput class YosoOutput(nn.Module):     def __init__(sel...

[View in documentation](modeling_yoso.py_docs.md)

### `BertPredictionHeadTransform`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPredictionHeadTransform class YosoPredictionHeadTransform(nn.Module):    ...

[View in documentation](modeling_yoso.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfOutput class YosoSelfOutput(nn.Module):     def __init__...

[View in documentation](modeling_yoso.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 6

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_yoso.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...ssary#position-ids)         inputs_embeds (`torch.FloatTensor` of shape `(batch_size, num_choices, sequence_len...

[View in documentation](modeling_yoso.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_yoso.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ight 2022 University of Wisconsin-Madison and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_yoso.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...     if not is_kernels_available():         raise ImportError("kernels is not installed, please install it with...

[View in documentation](modeling_yoso.py_docs.md)

### `LayerNorm`

Occurrences: 12

Context: ...ype_vocab_size, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_yoso.py_docs.md)

### `LongTensor`

Occurrences: 7

Context: ...kedLMOutput]:         r"""         labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modeling_yoso.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([YosoLayer(config) for _ in range(config.num_hidd...

[View in documentation](modeling_yoso.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...utputWithCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_yoso.py_docs.md)

### `NystromformerEmbeddings`

Occurrences: 1

Context: ...rmers.models.nystromformer.modeling_nystromformer.NystromformerEmbeddings class YosoEmbeddings(nn.Module):     """Construct...

[View in documentation](modeling_yoso.py_docs.md)

### `Optional`

Occurrences: 55

Context: ...ch YOSO model."""  import math from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_yoso.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_yoso.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_yoso.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch YOSO model."""  import math from typing import Op...

[View in documentation](modeling_yoso.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_yoso.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_yoso.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_yoso.py_docs.md)

### `ValueError`

Occurrences: 11

Context: ...en):     if len(query.size()) != 3:         raise ValueError("Query has incorrect size.")     if len(key.size(...

[View in documentation](modeling_yoso.py_docs.md)

### `YosoAttention`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class YosoAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_yoso.py_docs.md)

### `YosoClassificationHead`

Occurrences: 2

Context: ... attentions=outputs.attentions,         )   class YosoClassificationHead(nn.Module):     """Head for sentence-level classi...

[View in documentation](modeling_yoso.py_docs.md)

### `YosoConfig`

Occurrences: 2

Context: ...e,     logging, ) from .configuration_yoso import YosoConfig   logger = logging.get_logger(__name__)   lsh_cum...

[View in documentation](modeling_yoso.py_docs.md)

### `YosoCumulation`

Occurrences: 2

Context: ...return query_hash.int(), query_hash.int()   class YosoCumulation(torch.autograd.Function):     @staticmethod     d...

[View in documentation](modeling_yoso.py_docs.md)

### `YosoEmbeddings`

Occurrences: 2

Context: ...eling_nystromformer.NystromformerEmbeddings class YosoEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_yoso.py_docs.md)

### `YosoEncoder`

Occurrences: 2

Context: ...ntion_output)         return layer_output   class YosoEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_yoso.py_docs.md)

### `YosoForMaskedLM`

Occurrences: 2

Context: ...oss_attentions,         )   @auto_docstring class YosoForMaskedLM(YosoPreTrainedModel):     _tied_weights_keys = { ...

[View in documentation](modeling_yoso.py_docs.md)

### `YosoForMultipleChoice`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class YosoForMultipleChoice(YosoPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_yoso.py_docs.md)

### `YosoForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class YosoForQuestionAnswering(YosoPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_yoso.py_docs.md)

### `YosoForSequenceClassification`

Occurrences: 2

Context: ...oled output) e.g. for GLUE tasks.     """ ) class YosoForSequenceClassification(YosoPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_yoso.py_docs.md)

### `YosoForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class YosoForTokenClassification(YosoPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_yoso.py_docs.md)

### `YosoIntermediate`

Occurrences: 2

Context: ....models.bert.modeling_bert.BertIntermediate class YosoIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_yoso.py_docs.md)

### `YosoLMPredictionHead`

Occurrences: 3

Context: ...g_bert.BertLMPredictionHead with Bert->Yoso class YosoLMPredictionHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_yoso.py_docs.md)

### `YosoLSHCumulation`

Occurrences: 2

Context: ...e, grad_query, grad_key, grad_value, None   class YosoLSHCumulation(torch.autograd.Function):     @staticmethod     d...

[View in documentation](modeling_yoso.py_docs.md)

### `YosoLayer`

Occurrences: 3

Context: ...nput_tensor)         return hidden_states   class YosoLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_yoso.py_docs.md)

### `YosoModel`

Occurrences: 7

Context: ... init.zeros_(module.bias)   @auto_docstring class YosoModel(YosoPreTrainedModel):     def __init__(self, conf...

[View in documentation](modeling_yoso.py_docs.md)

### `YosoOnlyMLMHead`

Occurrences: 2

Context: ...deling_bert.BertOnlyMLMHead with Bert->Yoso class YosoOnlyMLMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_yoso.py_docs.md)

### `YosoOutput`

Occurrences: 2

Context: ...ormers.models.bert.modeling_bert.BertOutput class YosoOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_yoso.py_docs.md)

### `YosoPreTrainedModel`

Occurrences: 8

Context: ... return prediction_scores   @auto_docstring class YosoPreTrainedModel(PreTrainedModel):     config: YosoConfig     base...

[View in documentation](modeling_yoso.py_docs.md)

### `YosoPredictionHeadTransform`

Occurrences: 2

Context: ...t.modeling_bert.BertPredictionHeadTransform class YosoPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_yoso.py_docs.md)

### `YosoSelfAttention`

Occurrences: 2

Context: ...out(embeddings)         return embeddings   class YosoSelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_yoso.py_docs.md)

### `YosoSelfOutput`

Occurrences: 2

Context: ...rs.models.bert.modeling_bert.BertSelfOutput class YosoSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_yoso.py_docs.md)

### `__init__`

Occurrences: 36

Context: ..., position and token_type embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_yoso.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module: nn.Module):         """Initialize t...

[View in documentation](modeling_yoso.py_docs.md)

### `active_labels`

Occurrences: 2

Context: ... logits.view(-1, self.num_labels)                 active_labels = torch.where(                     active_loss, l...

[View in documentation](modeling_yoso.py_docs.md)

### `active_logits`

Occurrences: 2

Context: ...ss = attention_mask.view(-1) == 1                 active_logits = logits.view(-1, self.num_labels)               ...

[View in documentation](modeling_yoso.py_docs.md)

### `active_loss`

Occurrences: 2

Context: ...   if attention_mask is not None:                 active_loss = attention_mask.view(-1) == 1                 ac...

[View in documentation](modeling_yoso.py_docs.md)

### `add_cross_attention`

Occurrences: 2

Context: ...lf.attention = YosoAttention(config)         self.add_cross_attention = config.add_cross_attention         self.interme...

[View in documentation](modeling_yoso.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_yoso.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...s=False,         return_dict=True,     ):         all_hidden_states = () if output_hidden_states else None         al...

[View in documentation](modeling_yoso.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...es = () if output_hidden_states else None         all_self_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_yoso.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import (     auto_docstring,     is...

[View in documentation](modeling_yoso.py_docs.md)

### `attention_head_size`

Occurrences: 5

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_yoso.py_docs.md)

### `attention_mask`

Occurrences: 43

Context: ...          )      def forward(self, hidden_states, attention_mask=None, output_attentions=False):         batch_siz...

[View in documentation](modeling_yoso.py_docs.md)

### `attention_output`

Occurrences: 7

Context: ...tates, attention_mask, output_attentions)         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_yoso.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)          self.use_expectation = config.use_expec...

[View in documentation](modeling_yoso.py_docs.md)

### `auto_docstring`

Occurrences: 14

Context: ...ly_chunking_to_forward from ...utils import (     auto_docstring,     is_kernels_available,     is_ninja_available...

[View in documentation](modeling_yoso.py_docs.md)

### `backward`

Occurrences: 2

Context: ...eturn cumulation_value      @staticmethod     def backward(ctx, grad):         grad = to_contiguous(grad)   ...

[View in documentation](modeling_yoso.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...odel(PreTrainedModel):     config: YosoConfig     base_model_prefix = "yoso"     supports_gradient_checkpointing = Tr...

[View in documentation](modeling_yoso.py_docs.md)

### `batch_size`

Occurrences: 22

Context: ...tion_mask=None, output_attentions=False):         batch_size, seq_length, _ = hidden_states.shape         quer...

[View in documentation](modeling_yoso.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 4

Context: ... hasattr(self, "token_type_ids"):                 buffered_token_type_ids = self.token_type_ids[:, :seq_length]            ...

[View in documentation](modeling_yoso.py_docs.md)

### `buffered_token_type_ids_expanded`

Occurrences: 4

Context: ...lf.token_type_ids[:, :seq_length]                 buffered_token_type_ids_expanded = buffered_token_type_ids.expand(input_shape[0], ...

[View in documentation](modeling_yoso.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ... config):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_yoso.py_docs.md)

### `configuration_yoso`

Occurrences: 1

Context: ...    is_torch_cuda_available,     logging, ) from .configuration_yoso import YosoConfig   logger = logging.get_logger(_...

[View in documentation](modeling_yoso.py_docs.md)

### `context_layer`

Occurrences: 17

Context: ...r])          if self.use_expectation:             context_layer = YosoCumulation.apply(                 attention...

[View in documentation](modeling_yoso.py_docs.md)

### `conv_value_layer`

Occurrences: 2

Context: ...         )          if self.use_conv:             conv_value_layer = self.conv(value_layer * attention_mask[:, None,...

[View in documentation](modeling_yoso.py_docs.md)

### `conv_window`

Occurrences: 4

Context: ...nfig.hash_code_len         self.use_conv = config.conv_window is not None         self.use_fast_hash = config.u...

[View in documentation](modeling_yoso.py_docs.md)

### `cross_attentions`

Occurrences: 2

Context: ...ttentions=encoder_outputs.attentions,             cross_attentions=encoder_outputs.cross_attentions,         )   @au...

[View in documentation](modeling_yoso.py_docs.md)

### `cumulation_value`

Occurrences: 4

Context: ...y_mask[:, :, None] * key_mask[:, None, :]         cumulation_value = torch.matmul(expectation, value)          ctx.s...

[View in documentation](modeling_yoso.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...t_proj(x)         return x   @auto_docstring(     custom_intro="""     YOSO Model transformer with a sequence cl...

[View in documentation](modeling_yoso.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ..._shape, dtype=torch.long, device=device)          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_yoso.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_yoso.py_docs.md)

### `encoder_outputs`

Occurrences: 6

Context: ...   inputs_embeds=inputs_embeds,         )         encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_yoso.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_yoso.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_yoso.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...positions: Optional[torch.Tensor] = None,         end_positions: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_yoso.py_docs.md)

### `fast_hash`

Occurrences: 1

Context: ...  query_hash_code, key_hash_code = lsh_cumulation.fast_hash(                 query_mask, query, key_mask, key...

[View in documentation](modeling_yoso.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_yoso.py_docs.md)

### `forward`

Occurrences: 20

Context: ...rch.autograd.Function):     @staticmethod     def forward(ctx, query_mask, key_mask, query, key, value, con...

[View in documentation](modeling_yoso.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_yoso.py_docs.md)

### `get_kernel`

Occurrences: 2

Context: ...h `pip install kernels`")     from kernels import get_kernel      yoso = get_kernel("kernels-community/yoso") ...

[View in documentation](modeling_yoso.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...uration_yoso import YosoConfig   logger = logging.get_logger(__name__)   lsh_cumulation = None   def load_cuda...

[View in documentation](modeling_yoso.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.cls.predictions.decode...

[View in documentation](modeling_yoso.py_docs.md)

### `gpu_warp_size`

Occurrences: 4

Context: ... smaller than this are padded with zeros.         gpu_warp_size = 32          if (not self.use_expectation) and h...

[View in documentation](modeling_yoso.py_docs.md)

### `grad_key`

Occurrences: 5

Context: ...(weighted_exp, (hash_code_len / 2) * key)         grad_key = torch.matmul(weighted_exp.transpose(-1, -2), (h...

[View in documentation](modeling_yoso.py_docs.md)

### `grad_query`

Occurrences: 5

Context: ...d, value.transpose(-1, -2)) * expectation         grad_query = torch.matmul(weighted_exp, (hash_code_len / 2) ...

[View in documentation](modeling_yoso.py_docs.md)

### `grad_value`

Occurrences: 5

Context: ...ose(-1, -2), (hash_code_len / 2) * query)         grad_value = torch.matmul(expectation.transpose(-1, -2), gra...

[View in documentation](modeling_yoso.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_yoso.py_docs.md)

### `hash_code_len`

Occurrences: 24

Context: ...sk, key_mask, query, key, value, config):         hash_code_len = config["hash_code_len"]          expectation = ...

[View in documentation](modeling_yoso.py_docs.md)

### `hash_len`

Occurrences: 5

Context: ... p=2, dim=-1)   def hashing(query, key, num_hash, hash_len):     if len(query.size()) != 3:         raise Va...

[View in documentation](modeling_yoso.py_docs.md)

### `hashing`

Occurrences: 2

Context: ...ional.normalize(input_tensors, p=2, dim=-1)   def hashing(query, key, num_hash, hash_len):     if len(query...

[View in documentation](modeling_yoso.py_docs.md)

### `hashtable_capacity`

Occurrences: 6

Context: ...  hash_code_len = config["hash_code_len"]         hashtable_capacity = int(2**hash_code_len)          if config["use_f...

[View in documentation](modeling_yoso.py_docs.md)

### `head_dim`

Occurrences: 9

Context: ..., None])          batch_size, num_heads, seq_len, head_dim = query_layer.size()          query_layer = query...

[View in documentation](modeling_yoso.py_docs.md)

### `hidden_act`

Occurrences: 7

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_yoso.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is...

[View in documentation](modeling_yoso.py_docs.md)

### `hidden_size`

Occurrences: 29

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.po...

[View in documentation](modeling_yoso.py_docs.md)

### `hidden_state`

Occurrences: 2

Context: ...      return_dict=return_dict,         )          hidden_state = outputs[0]  # (bs * num_choices, seq_len, dim) ...

[View in documentation](modeling_yoso.py_docs.md)

### `hidden_states`

Occurrences: 66

Context: ...ntion_heads,             )      def forward(self, hidden_states, attention_mask=None, output_attentions=False):  ...

[View in documentation](modeling_yoso.py_docs.md)

### `ignore_index`

Occurrences: 2

Context: ...tive_loss, labels.view(-1), torch.tensor(loss_fct.ignore_index).type_as(labels)                 )               ...

[View in documentation](modeling_yoso.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_yoso.py_docs.md)

### `in_channels`

Occurrences: 1

Context: ...           self.conv = nn.Conv2d(                 in_channels=config.num_attention_heads,                 out_c...

[View in documentation](modeling_yoso.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_yoso.py_docs.md)

### `input_ids`

Occurrences: 36

Context: ...ersistent=False,         )      def forward(self, input_ids=None, token_type_ids=None, position_ids=None, inp...

[View in documentation](modeling_yoso.py_docs.md)

### `input_shape`

Occurrences: 9

Context: ...e):         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_yoso.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_yoso.py_docs.md)

### `input_tensors`

Occurrences: 11

Context: ...ulation = yoso.lsh_cumulation   def to_contiguous(input_tensors):     if isinstance(input_tensors, list):        ...

[View in documentation](modeling_yoso.py_docs.md)

### `inputs_embeds`

Occurrences: 36

Context: ...ids=None, token_type_ids=None, position_ids=None, inputs_embeds=None):         if input_ids is not None:         ...

[View in documentation](modeling_yoso.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_yoso.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_yoso.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_yoso.py_docs.md)

### `is_contiguous`

Occurrences: 2

Context: ...ensor in input_tensors:             if not tensor.is_contiguous():                 tensor = tensor.contiguous()  ...

[View in documentation](modeling_yoso.py_docs.md)

### `is_cuda`

Occurrences: 2

Context: ...uery, key, value])          use_cuda = query_mask.is_cuda         num_hash = config["num_hash"]         has...

[View in documentation](modeling_yoso.py_docs.md)

### `is_kernels_available`

Occurrences: 2

Context: ...rd from ...utils import (     auto_docstring,     is_kernels_available,     is_ninja_available,     is_torch_cuda_availa...

[View in documentation](modeling_yoso.py_docs.md)

### `is_ninja_available`

Occurrences: 2

Context: ...    auto_docstring,     is_kernels_available,     is_ninja_available,     is_torch_cuda_available,     logging, ) from...

[View in documentation](modeling_yoso.py_docs.md)

### `is_torch_cuda_available`

Occurrences: 2

Context: ...is_kernels_available,     is_ninja_available,     is_torch_cuda_available,     logging, ) from .configuration_yoso import Y...

[View in documentation](modeling_yoso.py_docs.md)

### `kernel_loaded`

Occurrences: 2

Context: ...nfig.num_attention_heads})"             )         kernel_loaded = lsh_cumulation is not None         if is_torch_...

[View in documentation](modeling_yoso.py_docs.md)

### `kernel_size`

Occurrences: 1

Context: ...nnels=config.num_attention_heads,                 kernel_size=(config.conv_window, 1),                 padding=...

[View in documentation](modeling_yoso.py_docs.md)

### `kernels`

Occurrences: 5

Context: ...s_kernels_available():         raise ImportError("kernels is not installed, please install it with `pip ins...

[View in documentation](modeling_yoso.py_docs.md)

### `key_binary`

Occurrences: 2

Context: ...  query_binary = (query_projection > 0).int()     key_binary = (key_projection > 0).int()     query_hash = tor...

[View in documentation](modeling_yoso.py_docs.md)

### `key_hash_code`

Occurrences: 8

Context: ...ig["use_fast_hash"]:             query_hash_code, key_hash_code = lsh_cumulation.fast_hash(                 query...

[View in documentation](modeling_yoso.py_docs.md)

### `key_layer`

Occurrences: 10

Context: ...e)             .transpose(1, 2)         )         key_layer = (             self.key(hidden_states)          ...

[View in documentation](modeling_yoso.py_docs.md)

### `key_mask`

Occurrences: 16

Context: ...   @staticmethod     def forward(ctx, query_mask, key_mask, query, key, value, config):         hash_code_le...

[View in documentation](modeling_yoso.py_docs.md)

### `key_projection`

Occurrences: 2

Context: ...y.size(0), query.size(1), num_hash, hash_len)     key_projection = torch.matmul(key, rmat).reshape(key.size(0), ke...

[View in documentation](modeling_yoso.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...n BaseModelOutputWithCrossAttentions(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_yoso.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...() if output_attentions else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_yoso.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_yoso.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...ttentions if we output attention weights          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_yoso.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(hidden_states, attention_mask, out...

[View in documentation](modeling_yoso.py_docs.md)

### `load_cuda_kernels`

Occurrences: 2

Context: ...et_logger(__name__)   lsh_cumulation = None   def load_cuda_kernels():     global lsh_cumulation     if not is_kernel...

[View in documentation](modeling_yoso.py_docs.md)

### `loss_fct`

Occurrences: 18

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()  # -100 index = padding toke...

[View in documentation](modeling_yoso.py_docs.md)

### `lsh_backward`

Occurrences: 5

Context: ...acity = int(2**hash_code_len)          if config["lsh_backward"]:             grad_value = lsh_cumulation.lsh_cu...

[View in documentation](modeling_yoso.py_docs.md)

### `lsh_config`

Occurrences: 3

Context: ....lsh_backward = config.lsh_backward          self.lsh_config = {             "hash_code_len": self.hash_code_l...

[View in documentation](modeling_yoso.py_docs.md)

### `lsh_cumulation`

Occurrences: 12

Context: ...oConfig   logger = logging.get_logger(__name__)   lsh_cumulation = None   def load_cuda_kernels():     global lsh_...

[View in documentation](modeling_yoso.py_docs.md)

### `lsh_weighted_cumulation`

Occurrences: 2

Context: ...        )             grad_query = lsh_cumulation.lsh_weighted_cumulation(                 query_mask,                 quer...

[View in documentation](modeling_yoso.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...ction_scores = self.cls(sequence_output)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_yoso.py_docs.md)

### `math`

Occurrences: 3

Context: ...er the License. """PyTorch YOSO model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_yoso.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings + 2, config.hidden_size)         self.token_type_...

[View in documentation](modeling_yoso.py_docs.md)

### `modeling_bert`

Occurrences: 6

Context: ... outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput class YosoSelfOutput(nn.Module):  ...

[View in documentation](modeling_yoso.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_yoso.py_docs.md)

### `modeling_nystromformer`

Occurrences: 1

Context: ...  # Copied from transformers.models.nystromformer.modeling_nystromformer.NystromformerEmbeddings class YosoEmbeddings(nn.M...

[View in documentation](modeling_yoso.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithCrossAttentions, ...

[View in documentation](modeling_yoso.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_yoso.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_yoso.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_yoso.py_docs.md)

### `new_embeddings`

Occurrences: 3

Context: ...ions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictions.decoder = new_embe...

[View in documentation](modeling_yoso.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...upports_gradient_checkpointing = True      @torch.no_grad()     def _init_weights(self, module: nn.Module):...

[View in documentation](modeling_yoso.py_docs.md)

### `normalize`

Occurrences: 5

Context: ...s.contiguous()         return input_tensors   def normalize(input_tensors):     if isinstance(input_tensors, ...

[View in documentation](modeling_yoso.py_docs.md)

### `num_attention_heads`

Occurrences: 12

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_yoso.py_docs.md)

### `num_choices`

Occurrences: 12

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modeling_yoso.py_docs.md)

### `num_hash`

Occurrences: 12

Context: ...t_tensors, p=2, dim=-1)   def hashing(query, key, num_hash, hash_len):     if len(query.size()) != 3:       ...

[View in documentation](modeling_yoso.py_docs.md)

### `num_heads`

Occurrences: 8

Context: ...tion_mask[:, None, :, None])          batch_size, num_heads, seq_len, head_dim = query_layer.size()          ...

[View in documentation](modeling_yoso.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...duleList([YosoLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_yoso.py_docs.md)

### `num_labels`

Occurrences: 20

Context: ...f.out_proj = nn.Linear(config.hidden_size, config.num_labels)          self.config = config      def forward(s...

[View in documentation](modeling_yoso.py_docs.md)

### `out_channels`

Occurrences: 1

Context: ...nnels=config.num_attention_heads,                 out_channels=config.num_attention_heads,                 kerne...

[View in documentation](modeling_yoso.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ....Dropout(config.hidden_dropout_prob)         self.out_proj = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_yoso.py_docs.md)

### `output_attentions`

Occurrences: 33

Context: ...forward(self, hidden_states, attention_mask=None, output_attentions=False):         batch_size, seq_length, _ = hidde...

[View in documentation](modeling_yoso.py_docs.md)

### `output_hidden_states`

Occurrences: 26

Context: ...sk=None,         output_attentions=False,         output_hidden_states=False,         return_dict=True,     ):         a...

[View in documentation](modeling_yoso.py_docs.md)

### `pad_size`

Occurrences: 4

Context: ...tation) and head_dim < gpu_warp_size:             pad_size = batch_size * num_heads, seq_len, gpu_warp_size ...

[View in documentation](modeling_yoso.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_yoso.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_yoso.py_docs.md)

### `pooled_output`

Occurrences: 6

Context: ...ts[0]  # (bs * num_choices, seq_len, dim)         pooled_output = hidden_state[:, 0]  # (bs * num_choices, dim)  ...

[View in documentation](modeling_yoso.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings + 2...

[View in documentation](modeling_yoso.py_docs.md)

### `position_ids`

Occurrences: 33

Context: ...nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_yoso.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_yoso.py_docs.md)

### `pre_classifier`

Occurrences: 2

Context: ...       self.yoso = YosoModel(config)         self.pre_classifier = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_yoso.py_docs.md)

### `prediction_scores`

Occurrences: 6

Context: ...ce_output: torch.Tensor) -> torch.Tensor:         prediction_scores = self.predictions(sequence_output)         retur...

[View in documentation](modeling_yoso.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_yoso.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_yoso.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...       self.yoso = YosoModel(config)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_yoso.py_docs.md)

### `query_binary`

Occurrences: 2

Context: ...key.size(0), key.size(1), num_hash, hash_len)     query_binary = (query_projection > 0).int()     key_binary = (...

[View in documentation](modeling_yoso.py_docs.md)

### `query_hash`

Occurrences: 4

Context: ...)     key_binary = (key_projection > 0).int()     query_hash = torch.sum(query_binary * raise_pow, dim=-1)    ...

[View in documentation](modeling_yoso.py_docs.md)

### `query_hash_code`

Occurrences: 8

Context: ...          if config["use_fast_hash"]:             query_hash_code, key_hash_code = lsh_cumulation.fast_hash(       ...

[View in documentation](modeling_yoso.py_docs.md)

### `query_layer`

Occurrences: 11

Context: ...size, seq_length, _ = hidden_states.shape         query_layer = (             self.query(hidden_states)        ...

[View in documentation](modeling_yoso.py_docs.md)

### `query_mask`

Occurrences: 20

Context: ...Function):     @staticmethod     def forward(ctx, query_mask, key_mask, query, key, value, config):         ha...

[View in documentation](modeling_yoso.py_docs.md)

### `query_projection`

Occurrences: 2

Context: ... torch.arange(hash_len, device=query.device)      query_projection = torch.matmul(query, rmat).reshape(query.size(0)...

[View in documentation](modeling_yoso.py_docs.md)

### `raise_pow`

Occurrences: 3

Context: ...2), num_hash * hash_len, device=query.device)     raise_pow = 2 ** torch.arange(hash_len, device=query.device...

[View in documentation](modeling_yoso.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_yoso.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ...         attention_mask.unsqueeze(1)             .repeat_interleave(num_heads, dim=1)             .reshape(batch_size...

[View in documentation](modeling_yoso.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ... logits = self.classifier(pooled_output)          reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_yoso.py_docs.md)

### `return_dict`

Occurrences: 44

Context: ...alse,         output_hidden_states=False,         return_dict=True,     ):         all_hidden_states = () if ou...

[View in documentation](modeling_yoso.py_docs.md)

### `save_for_backward`

Occurrences: 2

Context: ...e = torch.matmul(expectation, value)          ctx.save_for_backward(query_mask, key_mask, expectation, query, key, va...

[View in documentation](modeling_yoso.py_docs.md)

### `saved_tensors`

Occurrences: 2

Context: ...k, key_mask, expectation, query, key, value = ctx.saved_tensors         config = ctx.config          hash_code_le...

[View in documentation](modeling_yoso.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...tion_mask=None, output_attentions=False):         self_attention_outputs = self.attention(hidden_states, attention_mask, o...

[View in documentation](modeling_yoso.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...tion_mask=None, output_attentions=False):         self_outputs = self.self(hidden_states, attention_mask, output...

[View in documentation](modeling_yoso.py_docs.md)

### `seq_len`

Occurrences: 8

Context: ..., None, :, None])          batch_size, num_heads, seq_len, head_dim = query_layer.size()          query_lay...

[View in documentation](modeling_yoso.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = YosoAttention(config...

[View in documentation](modeling_yoso.py_docs.md)

### `seq_length`

Occurrences: 9

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_yoso.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modeling_yoso.py_docs.md)

### `sequence_output`

Occurrences: 15

Context: ...soLMPredictionHead(config)      def forward(self, sequence_output: torch.Tensor) -> torch.Tensor:         predictio...

[View in documentation](modeling_yoso.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_yoso.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...     return self.cls.predictions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictio...

[View in documentation](modeling_yoso.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_yoso.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_yoso.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_yoso.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...ts_embeds: Optional[torch.Tensor] = None,         start_positions: Optional[torch.Tensor] = None,         end_posit...

[View in documentation](modeling_yoso.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...ig: YosoConfig     base_model_prefix = "yoso"     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_yoso.py_docs.md)

### `to_contiguous`

Occurrences: 4

Context: ...")     lsh_cumulation = yoso.lsh_cumulation   def to_contiguous(input_tensors):     if isinstance(input_tensors, ...

[View in documentation](modeling_yoso.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_yoso.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ..._embeddings + 2, config.hidden_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_yoso.py_docs.md)

### `token_type_ids`

Occurrences: 38

Context: ...     )         self.register_buffer(             "token_type_ids",             torch.zeros(self.position_ids.size(...

[View in documentation](modeling_yoso.py_docs.md)

### `torch`

Occurrences: 100

Context: ...t math from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_yoso.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_yoso.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...     end_logits = end_logits.squeeze(-1)          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_yoso.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_yoso.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate class YosoIntermediate(nn.Module):     def __init...

[View in documentation](modeling_yoso.py_docs.md)

### `transformers.models.bert.modeling_bert.BertLMPredictionHead`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertLMPredictionHead with Bert->Yoso class YosoLMPredictionHead(nn.Mod...

[View in documentation](modeling_yoso.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOnlyMLMHead`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOnlyMLMHead with Bert->Yoso class YosoOnlyMLMHead(nn.Module):...

[View in documentation](modeling_yoso.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput class YosoOutput(nn.Module):     def __init__(sel...

[View in documentation](modeling_yoso.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPredictionHeadTransform`

Occurrences: 1

Context: ...ns=all_self_attentions,         )   # Copied from transformers.models.bert.modeling_bert.BertPredictionHeadTransform class YosoPredictionHeadTransform(nn.Module):    ...

[View in documentation](modeling_yoso.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfOutput`

Occurrences: 1

Context: ...t_layer,)          return outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput class YosoSelfOutput(nn.Module):     def __init__...

[View in documentation](modeling_yoso.py_docs.md)

### `transformers.models.nystromformer.modeling_nystromformer.NystromformerEmbeddings`

Occurrences: 1

Context: ...query, grad_key, grad_value, None   # Copied from transformers.models.nystromformer.modeling_nystromformer.NystromformerEmbeddings class YosoEmbeddings(nn.Module):     """Construct...

[View in documentation](modeling_yoso.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...els.view(-1), torch.tensor(loss_fct.ignore_index).type_as(labels)                 )                 loss = ...

[View in documentation](modeling_yoso.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_yoso.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ense. """PyTorch YOSO model."""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_yoso.py_docs.md)

### `use_conv`

Occurrences: 3

Context: ...hash_code_len = config.hash_code_len         self.use_conv = config.conv_window is not None         self.use...

[View in documentation](modeling_yoso.py_docs.md)

### `use_cuda`

Occurrences: 7

Context: ...uery_mask, key_mask, query, key, value])          use_cuda = query_mask.is_cuda         num_hash = config["n...

[View in documentation](modeling_yoso.py_docs.md)

### `use_expectation`

Occurrences: 6

Context: ...onfig.attention_probs_dropout_prob)          self.use_expectation = config.use_expectation         self.hash_code_l...

[View in documentation](modeling_yoso.py_docs.md)

### `use_fast_hash`

Occurrences: 5

Context: ...acity = int(2**hash_code_len)          if config["use_fast_hash"]:             query_hash_code, key_hash_code = l...

[View in documentation](modeling_yoso.py_docs.md)

### `use_return_dict`

Occurrences: 6

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_yoso.py_docs.md)

### `value_layer`

Occurrences: 9

Context: ...e)             .transpose(1, 2)         )         value_layer = (             self.value(hidden_states)        ...

[View in documentation](modeling_yoso.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_yoso.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_yoso.py_docs.md)

### `weighted_exp`

Occurrences: 6

Context: ... hash_code_len = config["hash_code_len"]          weighted_exp = torch.matmul(grad, value.transpose(-1, -2)) * e...

[View in documentation](modeling_yoso.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_yoso.py_docs.md)

### `word_embeddings`

Occurrences: 5

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_yoso.py_docs.md)

