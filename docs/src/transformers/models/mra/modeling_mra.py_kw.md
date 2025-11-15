# Keywords: modeling_mra.py

**File**: `src/transformers/models/mra/modeling_mra.py`
**Keywords extracted**: 267

---

## Keyword Index

### `ACT2FN`

Occurrences: 4

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_mra.py_docs.md)

### `AutoTokenizer`

Occurrences: 1

Context: ...ary.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_mra.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_mra.py_docs.md)

### `BaseModelOutputWithCrossAttentions`

Occurrences: 4

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutpu...

[View in documentation](modeling_mra.py_docs.md)

### `BertIntermediate`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertIntermediate class MraIntermediate(nn.Module):     def __init_...

[View in documentation](modeling_mra.py_docs.md)

### `BertOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertOutput class MraOutput(nn.Module):     def __init__(self...

[View in documentation](modeling_mra.py_docs.md)

### `BertPredictionHeadTransform`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertPredictionHeadTransform class MraPredictionHeadTransform(nn.Module):     ...

[View in documentation](modeling_mra.py_docs.md)

### `BertSelfOutput`

Occurrences: 1

Context: ...opied from transformers.models.bert.modeling_bert.BertSelfOutput class MraSelfOutput(nn.Module):     def __init__(...

[View in documentation](modeling_mra.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 6

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_mra.py_docs.md)

### `FloatTensor`

Occurrences: 1

Context: ...ssary#position-ids)         inputs_embeds (`torch.FloatTensor` of shape `(batch_size, num_choices, sequence_len...

[View in documentation](modeling_mra.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...ions import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_mra.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...ight 2023 University of Wisconsin-Madison and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](modeling_mra.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...     if not is_kernels_available():         raise ImportError("kernels is not installed, please install it with...

[View in documentation](modeling_mra.py_docs.md)

### `LayerNorm`

Occurrences: 12

Context: ...ype_vocab_size, config.hidden_size)          self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_mra.py_docs.md)

### `LongTensor`

Occurrences: 7

Context: ...kedLMOutput]:         r"""         labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modeling_mra.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...     self.config = config         self.layer = nn.ModuleList([MraLayer(config) for _ in range(config.num_hidde...

[View in documentation](modeling_mra.py_docs.md)

### `MraAttention`

Occurrences: 2

Context: ...nput_tensor)         return hidden_states   class MraAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mra.py_docs.md)

### `MraClassificationHead`

Occurrences: 2

Context: ..._yoso.YosoClassificationHead with Yoso->Mra class MraClassificationHead(nn.Module):     """Head for sentence-level classi...

[View in documentation](modeling_mra.py_docs.md)

### `MraConfig`

Occurrences: 2

Context: ...le,     logging, ) from .configuration_mra import MraConfig   logger = logging.get_logger(__name__)  mra_cuda...

[View in documentation](modeling_mra.py_docs.md)

### `MraEmbeddings`

Occurrences: 2

Context: ..._len, head_dim)      return context_layer   class MraEmbeddings(nn.Module):     """Construct the embeddings from ...

[View in documentation](modeling_mra.py_docs.md)

### `MraEncoder`

Occurrences: 2

Context: ...ntion_output)         return layer_output   class MraEncoder(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mra.py_docs.md)

### `MraForMaskedLM`

Occurrences: 2

Context: ...oss_attentions,         )   @auto_docstring class MraForMaskedLM(MraPreTrainedModel):     _tied_weights_keys = {  ...

[View in documentation](modeling_mra.py_docs.md)

### `MraForMultipleChoice`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class MraForMultipleChoice(MraPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_mra.py_docs.md)

### `MraForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class MraForQuestionAnswering(MraPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_mra.py_docs.md)

### `MraForSequenceClassification`

Occurrences: 2

Context: ...oled output) e.g. for GLUE tasks.     """ ) class MraForSequenceClassification(MraPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_mra.py_docs.md)

### `MraForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class MraForTokenClassification(MraPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_mra.py_docs.md)

### `MraIntermediate`

Occurrences: 2

Context: ....models.bert.modeling_bert.BertIntermediate class MraIntermediate(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mra.py_docs.md)

### `MraLMPredictionHead`

Occurrences: 3

Context: ...ng_bert.BertLMPredictionHead with Bert->Mra class MraLMPredictionHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mra.py_docs.md)

### `MraLayer`

Occurrences: 3

Context: ...nput_tensor)         return hidden_states   class MraLayer(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_mra.py_docs.md)

### `MraModel`

Occurrences: 7

Context: ... init.zeros_(module.bias)   @auto_docstring class MraModel(MraPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_mra.py_docs.md)

### `MraOnlyMLMHead`

Occurrences: 2

Context: ...odeling_bert.BertOnlyMLMHead with Bert->Mra class MraOnlyMLMHead(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mra.py_docs.md)

### `MraOutput`

Occurrences: 2

Context: ...ormers.models.bert.modeling_bert.BertOutput class MraOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mra.py_docs.md)

### `MraPreTrainedModel`

Occurrences: 8

Context: ...osoPreTrainedModel with Yoso->Mra,yoso->mra class MraPreTrainedModel(PreTrainedModel):     config: MraConfig     base_...

[View in documentation](modeling_mra.py_docs.md)

### `MraPredictionHeadTransform`

Occurrences: 2

Context: ...t.modeling_bert.BertPredictionHeadTransform class MraPredictionHeadTransform(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mra.py_docs.md)

### `MraReduceSum`

Occurrences: 2

Context: ...ery, indices, dense_key, query_num_block)   class MraReduceSum:     @staticmethod     def operator_call(sparse_q...

[View in documentation](modeling_mra.py_docs.md)

### `MraSampledDenseMatMul`

Occurrences: 3

Context: ...m_2_block, rounding_mode="floor")).long()   class MraSampledDenseMatMul(torch.autograd.Function):     @staticmethod     d...

[View in documentation](modeling_mra.py_docs.md)

### `MraSelfAttention`

Occurrences: 2

Context: ...out(embeddings)         return embeddings   class MraSelfAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mra.py_docs.md)

### `MraSelfOutput`

Occurrences: 2

Context: ...rs.models.bert.modeling_bert.BertSelfOutput class MraSelfOutput(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_mra.py_docs.md)

### `MraSparseDenseMatMul`

Occurrences: 3

Context: ...se_query, dense_key, indices, block_size)   class MraSparseDenseMatMul(torch.autograd.Function):     @staticmethod     d...

[View in documentation](modeling_mra.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...utputWithCrossAttentions,     MaskedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_mra.py_docs.md)

### `Optional`

Occurrences: 49

Context: ...rch MRA model."""  import math from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_mra.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_mra.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_mra.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch MRA model."""  import math from typing import Opt...

[View in documentation](modeling_mra.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_mra.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_mra.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_mra.py_docs.md)

### `ValueError`

Occurrences: 28

Context: ...if len(sparse_qk_prod.size()) != 4:         raise ValueError("sparse_qk_prod must be a 4-dimensional tensor.")...

[View in documentation](modeling_mra.py_docs.md)

### `YosoClassificationHead`

Occurrences: 1

Context: ...opied from transformers.models.yoso.modeling_yoso.YosoClassificationHead with Yoso->Mra class MraClassificationHead(nn.Mod...

[View in documentation](modeling_mra.py_docs.md)

### `YosoPreTrainedModel`

Occurrences: 1

Context: ...opied from transformers.models.yoso.modeling_yoso.YosoPreTrainedModel with Yoso->Mra,yoso->mra class MraPreTrainedModel...

[View in documentation](modeling_mra.py_docs.md)

### `__init__`

Occurrences: 36

Context: ..., position and token_type embeddings."""      def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_mra.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...heckpointing = True      @torch.no_grad()     def _init_weights(self, module: nn.Module):         """Initialize t...

[View in documentation](modeling_mra.py_docs.md)

### `active_labels`

Occurrences: 2

Context: ... logits.view(-1, self.num_labels)                 active_labels = torch.where(                     active_loss, l...

[View in documentation](modeling_mra.py_docs.md)

### `active_logits`

Occurrences: 2

Context: ...ss = attention_mask.view(-1) == 1                 active_logits = logits.view(-1, self.num_labels)               ...

[View in documentation](modeling_mra.py_docs.md)

### `active_loss`

Occurrences: 2

Context: ...   if attention_mask is not None:                 active_loss = attention_mask.view(-1) == 1                 ac...

[View in documentation](modeling_mra.py_docs.md)

### `add_cross_attention`

Occurrences: 2

Context: ...elf.attention = MraAttention(config)         self.add_cross_attention = config.add_cross_attention         self.interme...

[View in documentation](modeling_mra.py_docs.md)

### `all_head_size`

Occurrences: 5

Context: ...n_size / config.num_attention_heads)         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_mra.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...s=False,         return_dict=True,     ):         all_hidden_states = () if output_hidden_states else None          f...

[View in documentation](modeling_mra.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import (     auto_docstring,     is...

[View in documentation](modeling_mra.py_docs.md)

### `approx_mode`

Occurrences: 16

Context: ...lock_idxes(     low_resolution_logit, num_blocks, approx_mode, initial_prior_first_n_blocks, initial_prior_diag...

[View in documentation](modeling_mra.py_docs.md)

### `approx_model`

Occurrences: 1

Context: ...  raise ValueError(f"{approx_mode} is not a valid approx_model value.")      return indices, high_resolution_mas...

[View in documentation](modeling_mra.py_docs.md)

### `attention_head_size`

Occurrences: 10

Context: ...n_heads = config.num_attention_heads         self.attention_head_size = int(config.hidden_size / config.num_attention_h...

[View in documentation](modeling_mra.py_docs.md)

### `attention_mask`

Occurrences: 39

Context: ...al_n_blocks      def forward(self, hidden_states, attention_mask=None):         batch_size, seq_len, _ = hidden_st...

[View in documentation](modeling_mra.py_docs.md)

### `attention_output`

Occurrences: 7

Context: ... self.self(hidden_states, attention_mask)         attention_output = self.output(self_outputs[0], hidden_states)    ...

[View in documentation](modeling_mra.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...d_size)          self.dropout = nn.Dropout(config.attention_probs_dropout_prob)          self.num_block = (config.max_position_e...

[View in documentation](modeling_mra.py_docs.md)

### `auto_docstring`

Occurrences: 14

Context: ...ly_chunking_to_forward from ...utils import (     auto_docstring,     is_cuda_platform,     is_kernels_available, ...

[View in documentation](modeling_mra.py_docs.md)

### `backward`

Occurrences: 2

Context: ... return sparse_qk_prod      @staticmethod     def backward(ctx, grad):         dense_query, dense_key, indic...

[View in documentation](modeling_mra.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...Model(PreTrainedModel):     config: MraConfig     base_model_prefix = "mra"     supports_gradient_checkpointing = Tru...

[View in documentation](modeling_mra.py_docs.md)

### `batch_idx`

Occurrences: 4

Context: ....shape     num_block = seq_len // block_size      batch_idx = torch.arange(indices.size(0), dtype=torch.long,...

[View in documentation](modeling_mra.py_docs.md)

### `batch_size`

Occurrences: 48

Context: ...ve the same size in the zero-th dimension.")      batch_size, seq_len = mask.shape     num_block = seq_len // ...

[View in documentation](modeling_mra.py_docs.md)

### `block_per_row`

Occurrences: 1

Context: ...= (config.max_position_embeddings // 32) * config.block_per_row         self.num_block = min(self.num_block, int(...

[View in documentation](modeling_mra.py_docs.md)

### `block_size`

Occurrences: 59

Context: ...max_vals_scatter   def sparse_mask(mask, indices, block_size=32):     """     Converts attention mask to a spa...

[View in documentation](modeling_mra.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 4

Context: ... hasattr(self, "token_type_ids"):                 buffered_token_type_ids = self.token_type_ids[:, :seq_length]            ...

[View in documentation](modeling_mra.py_docs.md)

### `buffered_token_type_ids_expanded`

Occurrences: 4

Context: ...lf.token_type_ids[:, :seq_length]                 buffered_token_type_ids_expanded = buffered_token_type_ids.expand(input_shape[0], ...

[View in documentation](modeling_mra.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ... config):         super().__init__()         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_mra.py_docs.md)

### `configuration_mra`

Occurrences: 1

Context: ...    is_torch_cuda_available,     logging, ) from .configuration_mra import MraConfig   logger = logging.get_logger(__...

[View in documentation](modeling_mra.py_docs.md)

### `context_layer`

Occurrences: 18

Context: ...lution_normalizer * high_resolution_corr          context_layer = (high_resolution_attn_out + low_resolution_attn...

[View in documentation](modeling_mra.py_docs.md)

### `cross_attentions`

Occurrences: 2

Context: ...ttentions=encoder_outputs.attentions,             cross_attentions=encoder_outputs.cross_attentions,         )   @au...

[View in documentation](modeling_mra.py_docs.md)

### `custom_intro`

Occurrences: 1

Context: ...t_proj(x)         return x   @auto_docstring(     custom_intro="""     MRA Model transformer with a sequence cla...

[View in documentation](modeling_mra.py_docs.md)

### `dense_key`

Occurrences: 40

Context: ...      return mask   def mm_to_sparse(dense_query, dense_key, indices, block_size=32):     """     Performs Sa...

[View in documentation](modeling_mra.py_docs.md)

### `dense_qk_prod`

Occurrences: 4

Context: ...ous()     dense_key = dense_key.contiguous()      dense_qk_prod = mra_cuda_kernel.sparse_dense_mm(sparse_query, i...

[View in documentation](modeling_mra.py_docs.md)

### `dense_query`

Occurrences: 20

Context: ...k).long(), :]      return mask   def mm_to_sparse(dense_query, dense_key, indices, block_size=32):     """     ...

[View in documentation](modeling_mra.py_docs.md)

### `diagonal_mask`

Occurrences: 2

Context: ..._row, device=low_resolution_logit.device)         diagonal_mask = torch.tril(torch.triu(temp_mask, diagonal=-offs...

[View in documentation](modeling_mra.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...ention_mask(attention_mask, input_shape)          embedding_output = self.embeddings(             input_ids=input_id...

[View in documentation](modeling_mra.py_docs.md)

### `embedding_size`

Occurrences: 1

Context: ...num_attention_heads != 0 and not hasattr(config, "embedding_size"):             raise ValueError(                 ...

[View in documentation](modeling_mra.py_docs.md)

### `encoder_outputs`

Occurrences: 6

Context: ...   inputs_embeds=inputs_embeds,         )         encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_mra.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_mra.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_mra.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...positions: Optional[torch.Tensor] = None,         end_positions: Optional[torch.Tensor] = None,         output_hi...

[View in documentation](modeling_mra.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ...ed to make it broadcastable to all heads.         extended_attention_mask: torch.Tensor = self.get_extended_attention_mask(...

[View in documentation](modeling_mra.py_docs.md)

### `feed_forward_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.feed_forward_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_mra.py_docs.md)

### `forward`

Occurrences: 20

Context: ...rch.autograd.Function):     @staticmethod     def forward(ctx, dense_query, dense_key, indices, block_size)...

[View in documentation](modeling_mra.py_docs.md)

### `from_seq_length`

Occurrences: 1

Context: ... a self-attention mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case...

[View in documentation](modeling_mra.py_docs.md)

### `get_block_idxes`

Occurrences: 2

Context: ...nt, low_resolution_logit_row_max, value_hat   def get_block_idxes(     low_resolution_logit, num_blocks, approx_mod...

[View in documentation](modeling_mra.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 2

Context: ...1, 2)         )          # revert changes made by get_extended_attention_mask         attention_mask = 1.0 + attention_mask / 1...

[View in documentation](modeling_mra.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_mra.py_docs.md)

### `get_kernel`

Occurrences: 2

Context: ...h `pip install kernels`")     from kernels import get_kernel      mra_cuda_kernel = get_kernel("kernels-commun...

[View in documentation](modeling_mra.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...iguration_mra import MraConfig   logger = logging.get_logger(__name__)  mra_cuda_kernel = None   def load_cuda...

[View in documentation](modeling_mra.py_docs.md)

### `get_low_resolution_logit`

Occurrences: 3

Context: ...m_block * block_size)         return output   def get_low_resolution_logit(query, key, block_size, mask=None, value=None):  ...

[View in documentation](modeling_mra.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.cls.predictions.decode...

[View in documentation](modeling_mra.py_docs.md)

### `global_idxes`

Occurrences: 2

Context: ... dtype=torch.long, device=indices.device)         global_idxes = (             torch.div(indices, key_num_block,...

[View in documentation](modeling_mra.py_docs.md)

### `gpu_warp_size`

Occurrences: 4

Context: ... smaller than this are padded with zeros.         gpu_warp_size = 32          if self.attention_head_size < gpu_w...

[View in documentation](modeling_mra.py_docs.md)

### `grad_key`

Occurrences: 4

Context: ...(indices, query_num_block, key_num_block)         grad_key = sparse_dense_mm(grad.transpose(-1, -2), indices...

[View in documentation](modeling_mra.py_docs.md)

### `grad_query`

Occurrences: 4

Context: ...), indices_T, dense_query, key_num_block)         grad_query = sparse_dense_mm(grad, indices, dense_key, query...

[View in documentation](modeling_mra.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...in range(config.num_hidden_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_mra.py_docs.md)

### `head_dim`

Occurrences: 15

Context: ...n approximation.     """     batch_size, seq_len, head_dim = query.size()      num_block_per_row = seq_len /...

[View in documentation](modeling_mra.py_docs.md)

### `hidden_act`

Occurrences: 7

Context: ...g.intermediate_size)         if isinstance(config.hidden_act, str):             self.intermediate_act_fn = ACT...

[View in documentation](modeling_mra.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 5

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is...

[View in documentation](modeling_mra.py_docs.md)

### `hidden_size`

Occurrences: 29

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.po...

[View in documentation](modeling_mra.py_docs.md)

### `hidden_state`

Occurrences: 2

Context: ...      return_dict=return_dict,         )          hidden_state = outputs[0]  # (bs * num_choices, seq_len, dim) ...

[View in documentation](modeling_mra.py_docs.md)

### `hidden_states`

Occurrences: 66

Context: ...al_prior_diagonal_n_blocks      def forward(self, hidden_states, attention_mask=None):         batch_size, seq_le...

[View in documentation](modeling_mra.py_docs.md)

### `high_resolution_attn`

Occurrences: 3

Context: ... - sparse_mask(mask, indices)[:, :, :, None])     high_resolution_attn = torch.exp(high_resolution_logit)     high_resol...

[View in documentation](modeling_mra.py_docs.md)

### `high_resolution_attn_out`

Occurrences: 5

Context: ...ution_attn = torch.exp(high_resolution_logit)     high_resolution_attn_out = MraSparseDenseMatMul.operator_call(         hig...

[View in documentation](modeling_mra.py_docs.md)

### `high_resolution_corr`

Occurrences: 3

Context: ...olution_normalizer * low_resolution_corr          high_resolution_corr = torch.exp(-log_correction * (log_correction > 0...

[View in documentation](modeling_mra.py_docs.md)

### `high_resolution_logit`

Occurrences: 7

Context: ...  initial_prior_diagonal_n_blocks,         )      high_resolution_logit = MraSampledDenseMatMul.operator_call(         qu...

[View in documentation](modeling_mra.py_docs.md)

### `high_resolution_mask`

Occurrences: 5

Context: ...ld = top_k_vals.values.min(dim=-1).values         high_resolution_mask = (low_resolution_logit >= threshold[:, None, Non...

[View in documentation](modeling_mra.py_docs.md)

### `high_resolution_normalizer`

Occurrences: 5

Context: ...attn, indices, value, num_block_per_row     )     high_resolution_normalizer = MraReduceSum.operator_call(         high_resolu...

[View in documentation](modeling_mra.py_docs.md)

### `ignore_index`

Occurrences: 2

Context: ...tive_loss, labels.view(-1), torch.tensor(loss_fct.ignore_index).type_as(labels)                 )               ...

[View in documentation](modeling_mra.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_mra.py_docs.md)

### `index_add`

Occurrences: 1

Context: ...arse_query.device         )         output = temp.index_add(0, global_idxes, sparse_query).reshape(batch_size...

[View in documentation](modeling_mra.py_docs.md)

### `index_max`

Occurrences: 1

Context: ...     max_vals, max_vals_scatter = mra_cuda_kernel.index_max(index_vals, indices, query_num_block, key_num_blo...

[View in documentation](modeling_mra.py_docs.md)

### `index_vals`

Occurrences: 4

Context: ...rd dimension of sparse_qk_prod must be 32.")      index_vals = sparse_qk_prod.max(dim=-2).values.transpose(-1,...

[View in documentation](modeling_mra.py_docs.md)

### `initial_prior_diagonal_n_blocks`

Occurrences: 9

Context: ...locks, approx_mode, initial_prior_first_n_blocks, initial_prior_diagonal_n_blocks ):     """     Compute the indices of the subset ...

[View in documentation](modeling_mra.py_docs.md)

### `initial_prior_first_n_blocks`

Occurrences: 12

Context: ...   low_resolution_logit, num_blocks, approx_mode, initial_prior_first_n_blocks, initial_prior_diagonal_n_blocks ):     """     C...

[View in documentation](modeling_mra.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_mra.py_docs.md)

### `input_ids`

Occurrences: 36

Context: ...ersistent=False,         )      def forward(self, input_ids=None, token_type_ids=None, position_ids=None, inp...

[View in documentation](modeling_mra.py_docs.md)

### `input_shape`

Occurrences: 10

Context: ...e):         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_mra.py_docs.md)

### `input_tensor`

Occurrences: 4

Context: ...   def forward(self, hidden_states: torch.Tensor, input_tensor: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_mra.py_docs.md)

### `inputs_embeds`

Occurrences: 36

Context: ...ids=None, token_type_ids=None, position_ids=None, inputs_embeds=None):         if input_ids is not None:         ...

[View in documentation](modeling_mra.py_docs.md)

### `intermediate_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.intermediate_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_mra.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ...ed_forward_chunk(self, attention_output):         intermediate_output = self.intermediate(attention_output)         lay...

[View in documentation](modeling_mra.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...self.dense = nn.Linear(config.hidden_size, config.intermediate_size)         if isinstance(config.hidden_act, str):  ...

[View in documentation](modeling_mra.py_docs.md)

### `is_cuda_platform`

Occurrences: 2

Context: ...rd from ...utils import (     auto_docstring,     is_cuda_platform,     is_kernels_available,     is_ninja_available...

[View in documentation](modeling_mra.py_docs.md)

### `is_kernels_available`

Occurrences: 2

Context: ...t (     auto_docstring,     is_cuda_platform,     is_kernels_available,     is_ninja_available,     is_torch_cuda_availa...

[View in documentation](modeling_mra.py_docs.md)

### `is_ninja_available`

Occurrences: 2

Context: ...  is_cuda_platform,     is_kernels_available,     is_ninja_available,     is_torch_cuda_available,     logging, ) from...

[View in documentation](modeling_mra.py_docs.md)

### `is_torch_cuda_available`

Occurrences: 2

Context: ...is_kernels_available,     is_ninja_available,     is_torch_cuda_available,     logging, ) from .configuration_mra import Mr...

[View in documentation](modeling_mra.py_docs.md)

### `kernel_loaded`

Occurrences: 2

Context: ...fig.num_attention_heads})"             )          kernel_loaded = mra_cuda_kernel is not None         if is_torch...

[View in documentation](modeling_mra.py_docs.md)

### `kernels`

Occurrences: 5

Context: ...s_kernels_available():         raise ImportError("kernels is not installed, please install it with `pip ins...

[View in documentation](modeling_mra.py_docs.md)

### `key_hat`

Occurrences: 3

Context: ... token_count[:, :, None] + 1e-6         )         key_hat = key.reshape(batch_size, num_block_per_row, bloc...

[View in documentation](modeling_mra.py_docs.md)

### `key_layer`

Occurrences: 5

Context: ...e)             .transpose(1, 2)         )         key_layer = (             self.key(hidden_states)          ...

[View in documentation](modeling_mra.py_docs.md)

### `key_num_block`

Occurrences: 10

Context: ...rse_max(sparse_qk_prod, indices, query_num_block, key_num_block):     """     Computes maximum values for softmax...

[View in documentation](modeling_mra.py_docs.md)

### `key_size`

Occurrences: 8

Context: ...size, query_size, dim = dense_query.size()     _, key_size, dim = dense_key.size()      if query_size % bloc...

[View in documentation](modeling_mra.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...n BaseModelOutputWithCrossAttentions(             last_hidden_state=hidden_states,             hidden_states=all_hidd...

[View in documentation](modeling_mra.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...if output_hidden_states else None          for i, layer_module in enumerate(self.layer):             if output_h...

[View in documentation](modeling_mra.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...orm = nn.LayerNorm(config.hidden_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_mra.py_docs.md)

### `layer_output`

Occurrences: 4

Context: ...ttentions if we output attention weights          layer_output = apply_chunking_to_forward(             self.fee...

[View in documentation](modeling_mra.py_docs.md)

### `layer_outputs`

Occurrences: 2

Context: ...all_hidden_states + (hidden_states,)              layer_outputs = layer_module(hidden_states, attention_mask)    ...

[View in documentation](modeling_mra.py_docs.md)

### `load_cuda_kernels`

Occurrences: 2

Context: ...et_logger(__name__)  mra_cuda_kernel = None   def load_cuda_kernels():     global mra_cuda_kernel     if not is_kerne...

[View in documentation](modeling_mra.py_docs.md)

### `log_correction`

Occurrences: 7

Context: ...).reshape(meta_batch, seq_len)         )          log_correction = low_resolution_logit_row_max.repeat(1, 1, block...

[View in documentation](modeling_mra.py_docs.md)

### `loss_fct`

Occurrences: 18

Context: ...= None         if labels is not None:             loss_fct = CrossEntropyLoss()  # -100 index = padding toke...

[View in documentation](modeling_mra.py_docs.md)

### `low_resolution_attn`

Occurrences: 3

Context: ..._row     )      if approx_mode == "full":         low_resolution_attn = (             torch.exp(low_resolution_logit - ...

[View in documentation](modeling_mra.py_docs.md)

### `low_resolution_attn_out`

Occurrences: 4

Context: ...     * token_count[:, None, :]         )          low_resolution_attn_out = (             torch.matmul(low_resolution_attn,...

[View in documentation](modeling_mra.py_docs.md)

### `low_resolution_corr`

Occurrences: 3

Context: ...  log_correction = log_correction * mask          low_resolution_corr = torch.exp(log_correction * (log_correction <= 0...

[View in documentation](modeling_mra.py_docs.md)

### `low_resolution_logit`

Occurrences: 20

Context: ..._per_row, block_size, head_dim).mean(dim=-2)      low_resolution_logit = torch.matmul(query_hat, key_hat.transpose(-1, -...

[View in documentation](modeling_mra.py_docs.md)

### `low_resolution_logit_normalized`

Occurrences: 2

Context: ... or "sparse"')      with torch.no_grad():         low_resolution_logit_normalized = low_resolution_logit - low_resolution_logit_row...

[View in documentation](modeling_mra.py_docs.md)

### `low_resolution_logit_row_max`

Occurrences: 7

Context: ...hat.transpose(-1, -2)) / math.sqrt(head_dim)      low_resolution_logit_row_max = low_resolution_logit.max(dim=-1, keepdims=True)...

[View in documentation](modeling_mra.py_docs.md)

### `low_resolution_normalizer`

Occurrences: 4

Context: ...(meta_batch, seq_len, head_dim)         )         low_resolution_normalizer = (             low_resolution_attn.sum(dim=-1)[:...

[View in documentation](modeling_mra.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...ction_scores = self.cls(sequence_output)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_mra.py_docs.md)

### `math`

Occurrences: 3

Context: ...der the License. """PyTorch MRA model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_mra.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings + 2, config.hidden_size)         self.token_type_...

[View in documentation](modeling_mra.py_docs.md)

### `max_vals`

Occurrences: 4

Context: ...ces.int()     indices = indices.contiguous()      max_vals, max_vals_scatter = mra_cuda_kernel.index_max(ind...

[View in documentation](modeling_mra.py_docs.md)

### `max_vals_scatter`

Occurrences: 6

Context: ...    indices = indices.contiguous()      max_vals, max_vals_scatter = mra_cuda_kernel.index_max(index_vals, indices, ...

[View in documentation](modeling_mra.py_docs.md)

### `meta_batch`

Occurrences: 7

Context: ...e, num_head, seq_len, head_dim = query.size()     meta_batch = batch_size * num_head      if seq_len % block_s...

[View in documentation](modeling_mra.py_docs.md)

### `mm_to_sparse`

Occurrences: 4

Context: ...es % num_block).long(), :]      return mask   def mm_to_sparse(dense_query, dense_key, indices, block_size=32): ...

[View in documentation](modeling_mra.py_docs.md)

### `modeling_bert`

Occurrences: 6

Context: ... outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput class MraSelfOutput(nn.Module):   ...

[View in documentation](modeling_mra.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_mra.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithCrossAttentions, ...

[View in documentation](modeling_mra.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_mra.py_docs.md)

### `modeling_yoso`

Occurrences: 2

Context: ..._docstring # Copied from transformers.models.yoso.modeling_yoso.YosoPreTrainedModel with Yoso->Mra,yoso->mra clas...

[View in documentation](modeling_mra.py_docs.md)

### `mra2_attention`

Occurrences: 2

Context: ...)      return indices, high_resolution_mask   def mra2_attention(     query,     key,     value,     mask,     num...

[View in documentation](modeling_mra.py_docs.md)

### `mra_cuda_kernel`

Occurrences: 8

Context: ...raConfig   logger = logging.get_logger(__name__)  mra_cuda_kernel = None   def load_cuda_kernels():     global mra_...

[View in documentation](modeling_mra.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_mra.py_docs.md)

### `new_context_layer_shape`

Occurrences: 2

Context: ...xt_layer.permute(0, 2, 1, 3).contiguous()         new_context_layer_shape = context_layer.size()[:-2] + (self.all_head_size...

[View in documentation](modeling_mra.py_docs.md)

### `new_embeddings`

Occurrences: 3

Context: ...ions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictions.decoder = new_embe...

[View in documentation](modeling_mra.py_docs.md)

### `no_grad`

Occurrences: 3

Context: ... elif approx_mode == "sparse":         with torch.no_grad():             low_resolution_logit, token_count,...

[View in documentation](modeling_mra.py_docs.md)

### `num_attention_heads`

Occurrences: 13

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_mra.py_docs.md)

### `num_block`

Occurrences: 11

Context: ...sion.")      batch_size, seq_len = mask.shape     num_block = seq_len // block_size      batch_idx = torch.ar...

[View in documentation](modeling_mra.py_docs.md)

### `num_block_per_row`

Occurrences: 15

Context: ...batch_size, seq_len, head_dim = query.size()      num_block_per_row = seq_len // block_size      value_hat = None    ...

[View in documentation](modeling_mra.py_docs.md)

### `num_blocks`

Occurrences: 4

Context: ...   def get_block_idxes(     low_resolution_logit, num_blocks, approx_mode, initial_prior_first_n_blocks, initi...

[View in documentation](modeling_mra.py_docs.md)

### `num_choices`

Occurrences: 12

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modeling_mra.py_docs.md)

### `num_head`

Occurrences: 3

Context: ...ros_like(query).requires_grad_()      batch_size, num_head, seq_len, head_dim = query.size()     meta_batch ...

[View in documentation](modeling_mra.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...oduleList([MraLayer(config) for _ in range(config.num_hidden_layers)])         self.gradient_checkpointing = False   ...

[View in documentation](modeling_mra.py_docs.md)

### `num_labels`

Occurrences: 20

Context: ...f.out_proj = nn.Linear(config.hidden_size, config.num_labels)          self.config = config      def forward(s...

[View in documentation](modeling_mra.py_docs.md)

### `operator_call`

Occurrences: 6

Context: ..., grad_key, None, None      @staticmethod     def operator_call(dense_query, dense_key, indices, block_size=32): ...

[View in documentation](modeling_mra.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ....Dropout(config.hidden_dropout_prob)         self.out_proj = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_mra.py_docs.md)

### `output_hidden_states`

Occurrences: 26

Context: ...dden_states,         attention_mask=None,         output_hidden_states=False,         return_dict=True,     ):         a...

[View in documentation](modeling_mra.py_docs.md)

### `pad_size`

Occurrences: 4

Context: ....attention_head_size < gpu_warp_size:             pad_size = batch_size, self.num_attention_heads, seq_len, ...

[View in documentation](modeling_mra.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_mra.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_mra.py_docs.md)

### `pooled_output`

Occurrences: 6

Context: ...ts[0]  # (bs * num_choices, seq_len, dim)         pooled_output = hidden_state[:, 0]  # (bs * num_choices, dim)  ...

[View in documentation](modeling_mra.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings + 2...

[View in documentation](modeling_mra.py_docs.md)

### `position_ids`

Occurrences: 33

Context: ...nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_mra.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_mra.py_docs.md)

### `pre_classifier`

Occurrences: 2

Context: ...         self.mra = MraModel(config)         self.pre_classifier = nn.Linear(config.hidden_size, config.hidden_siz...

[View in documentation](modeling_mra.py_docs.md)

### `prediction_scores`

Occurrences: 6

Context: ...ce_output: torch.Tensor) -> torch.Tensor:         prediction_scores = self.predictions(sequence_output)         retur...

[View in documentation](modeling_mra.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_mra.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_mra.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...         self.mra = MraModel(config)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_mra.py_docs.md)

### `query_hat`

Occurrences: 3

Context: ...um_block_per_row, block_size).sum(dim=-1)         query_hat = query.reshape(batch_size, num_block_per_row, bl...

[View in documentation](modeling_mra.py_docs.md)

### `query_layer`

Occurrences: 5

Context: ...ch_size, seq_len, _ = hidden_states.shape         query_layer = (             self.query(hidden_states)        ...

[View in documentation](modeling_mra.py_docs.md)

### `query_num_block`

Occurrences: 22

Context: ...y/mra")   def sparse_max(sparse_qk_prod, indices, query_num_block, key_num_block):     """     Computes maximum val...

[View in documentation](modeling_mra.py_docs.md)

### `query_size`

Occurrences: 4

Context: ...se Matrix Multiplication.     """     batch_size, query_size, dim = dense_query.size()     _, key_size, dim = ...

[View in documentation](modeling_mra.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ... memory and exported when serialized         self.register_buffer("position_ids", torch.arange(config.max_position_...

[View in documentation](modeling_mra.py_docs.md)

### `requires_grad_`

Occurrences: 1

Context: ...l is None:         return torch.zeros_like(query).requires_grad_()      batch_size, num_head, seq_len, head_dim = ...

[View in documentation](modeling_mra.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ... logits = self.classifier(pooled_output)          reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_mra.py_docs.md)

### `return_dict`

Occurrences: 44

Context: ...None,         output_hidden_states=False,         return_dict=True,     ):         all_hidden_states = () if ou...

[View in documentation](modeling_mra.py_docs.md)

### `rounding_mode`

Occurrences: 2

Context: ...) * dim_1_block + torch.div(indices, dim_2_block, rounding_mode="floor")).long()   class MraSampledDenseMatMul(to...

[View in documentation](modeling_mra.py_docs.md)

### `save_for_backward`

Occurrences: 2

Context: ...uery, dense_key, indices, block_size)         ctx.save_for_backward(dense_query, dense_key, indices)         ctx.bloc...

[View in documentation](modeling_mra.py_docs.md)

### `saved_tensors`

Occurrences: 2

Context: ...d):         dense_query, dense_key, indices = ctx.saved_tensors         block_size = ctx.block_size         query...

[View in documentation](modeling_mra.py_docs.md)

### `self_attention_outputs`

Occurrences: 3

Context: ...elf, hidden_states, attention_mask=None):         self_attention_outputs = self.attention(hidden_states, attention_mask)  ...

[View in documentation](modeling_mra.py_docs.md)

### `self_outputs`

Occurrences: 3

Context: ...elf, hidden_states, attention_mask=None):         self_outputs = self.self(hidden_states, attention_mask)       ...

[View in documentation](modeling_mra.py_docs.md)

### `seq_len`

Occurrences: 19

Context: ...size in the zero-th dimension.")      batch_size, seq_len = mask.shape     num_block = seq_len // block_siz...

[View in documentation](modeling_mra.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.attention = MraAttention(config)...

[View in documentation](modeling_mra.py_docs.md)

### `seq_length`

Occurrences: 8

Context: ... input_shape = inputs_embeds.size()[:-1]          seq_length = input_shape[1]          if position_ids is None...

[View in documentation](modeling_mra.py_docs.md)

### `sequence_length`

Occurrences: 6

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modeling_mra.py_docs.md)

### `sequence_output`

Occurrences: 15

Context: ...raLMPredictionHead(config)      def forward(self, sequence_output: torch.Tensor) -> torch.Tensor:         predictio...

[View in documentation](modeling_mra.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_mra.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...     return self.cls.predictions.decoder      def set_output_embeddings(self, new_embeddings):         self.cls.predictio...

[View in documentation](modeling_mra.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_mra.py_docs.md)

### `sparse_dense_mm`

Occurrences: 6

Context: ...arse(dense_query, dense_key, indices.int())   def sparse_dense_mm(sparse_query, indices, dense_key, query_num_block...

[View in documentation](modeling_mra.py_docs.md)

### `sparse_mask`

Occurrences: 2

Context: ..., :]      return max_vals, max_vals_scatter   def sparse_mask(mask, indices, block_size=32):     """     Conver...

[View in documentation](modeling_mra.py_docs.md)

### `sparse_max`

Occurrences: 2

Context: ...ernel = get_kernel("kernels-community/mra")   def sparse_max(sparse_qk_prod, indices, query_num_block, key_num...

[View in documentation](modeling_mra.py_docs.md)

### `sparse_qk_prod`

Occurrences: 12

Context: ..._kernel("kernels-community/mra")   def sparse_max(sparse_qk_prod, indices, query_num_block, key_num_block):     ""...

[View in documentation](modeling_mra.py_docs.md)

### `sparse_query`

Occurrences: 28

Context: ..., dense_key, indices.int())   def sparse_dense_mm(sparse_query, indices, dense_key, query_num_block, block_size=...

[View in documentation](modeling_mra.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_mra.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_mra.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...ts_embeds: Optional[torch.Tensor] = None,         start_positions: Optional[torch.Tensor] = None,         end_posit...

[View in documentation](modeling_mra.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...nfig: MraConfig     base_model_prefix = "mra"     supports_gradient_checkpointing = True      @torch.no_grad()     def _init_weight...

[View in documentation](modeling_mra.py_docs.md)

### `temp_mask`

Occurrences: 2

Context: ...et = initial_prior_diagonal_n_blocks // 2         temp_mask = torch.ones(total_blocks_per_row, total_blocks_p...

[View in documentation](modeling_mra.py_docs.md)

### `to_seq_length`

Occurrences: 1

Context: ... mask of dimensions [batch_size, from_seq_length, to_seq_length]         # ourselves in which case we just need t...

[View in documentation](modeling_mra.py_docs.md)

### `token_count`

Occurrences: 11

Context: ...value_hat = None     if mask is not None:         token_count = mask.reshape(batch_size, num_block_per_row, blo...

[View in documentation](modeling_mra.py_docs.md)

### `token_type`

Occurrences: 1

Context: ..."Construct the embeddings from word, position and token_type embeddings."""      def __init__(self, config):  ...

[View in documentation](modeling_mra.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ..._embeddings + 2, config.hidden_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hid...

[View in documentation](modeling_mra.py_docs.md)

### `token_type_ids`

Occurrences: 38

Context: ...) + 2)         self.register_buffer(             "token_type_ids",             torch.zeros(self.position_ids.size(...

[View in documentation](modeling_mra.py_docs.md)

### `top_k_vals`

Occurrences: 3

Context: ...nitial_prior_first_n_blocks] + 5e3         )      top_k_vals = torch.topk(         low_resolution_logit.reshap...

[View in documentation](modeling_mra.py_docs.md)

### `torch`

Occurrences: 104

Context: ...t math from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_mra.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_mra.py_docs.md)

### `total_blocks_per_row`

Occurrences: 3

Context: ...sed in the approximation.     """     batch_size, total_blocks_per_row, _ = low_resolution_logit.shape      if initial_p...

[View in documentation](modeling_mra.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...     end_logits = end_logits.squeeze(-1)          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_mra.py_docs.md)

### `transform_act_fn`

Occurrences: 3

Context: ...nstance(config.hidden_act, str):             self.transform_act_fn = ACT2FN[config.hidden_act]         else:        ...

[View in documentation](modeling_mra.py_docs.md)

### `transformers.models.bert.modeling_bert.BertIntermediate`

Occurrences: 1

Context: ...utput them         return outputs   # Copied from transformers.models.bert.modeling_bert.BertIntermediate class MraIntermediate(nn.Module):     def __init_...

[View in documentation](modeling_mra.py_docs.md)

### `transformers.models.bert.modeling_bert.BertLMPredictionHead`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertLMPredictionHead with Bert->Mra class MraLMPredictionHead(nn.Modul...

[View in documentation](modeling_mra.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOnlyMLMHead`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOnlyMLMHead with Bert->Mra class MraOnlyMLMHead(nn.Module):  ...

[View in documentation](modeling_mra.py_docs.md)

### `transformers.models.bert.modeling_bert.BertOutput`

Occurrences: 1

Context: ...tes)         return hidden_states   # Copied from transformers.models.bert.modeling_bert.BertOutput class MraOutput(nn.Module):     def __init__(self...

[View in documentation](modeling_mra.py_docs.md)

### `transformers.models.bert.modeling_bert.BertPredictionHeadTransform`

Occurrences: 1

Context: ...ates=all_hidden_states,         )   # Copied from transformers.models.bert.modeling_bert.BertPredictionHeadTransform class MraPredictionHeadTransform(nn.Module):     ...

[View in documentation](modeling_mra.py_docs.md)

### `transformers.models.bert.modeling_bert.BertSelfOutput`

Occurrences: 1

Context: ...t_layer,)          return outputs   # Copied from transformers.models.bert.modeling_bert.BertSelfOutput class MraSelfOutput(nn.Module):     def __init__(...

[View in documentation](modeling_mra.py_docs.md)

### `transformers.models.yoso.modeling_yoso.YosoClassificationHead`

Occurrences: 1

Context: ...ons=outputs.attentions,         )   # Copied from transformers.models.yoso.modeling_yoso.YosoClassificationHead with Yoso->Mra class MraClassificationHead(nn.Mod...

[View in documentation](modeling_mra.py_docs.md)

### `transformers.models.yoso.modeling_yoso.YosoPreTrainedModel`

Occurrences: 1

Context: ...prediction_scores   @auto_docstring # Copied from transformers.models.yoso.modeling_yoso.YosoPreTrainedModel with Yoso->Mra,yoso->mra class MraPreTrainedModel...

[View in documentation](modeling_mra.py_docs.md)

### `transpose_indices`

Occurrences: 3

Context: ...* block_size, dim)     return dense_qk_prod   def transpose_indices(indices, dim_1_block, dim_2_block):     return ((...

[View in documentation](modeling_mra.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...els.view(-1), torch.tensor(loss_fct.ignore_index).type_as(labels)                 )                 loss = ...

[View in documentation](modeling_mra.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.hidden_size)          self.LayerNorm = nn...

[View in documentation](modeling_mra.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense. """PyTorch MRA model."""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_mra.py_docs.md)

### `use_return_dict`

Occurrences: 6

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_mra.py_docs.md)

### `value_hat`

Occurrences: 6

Context: ...   num_block_per_row = seq_len // block_size      value_hat = None     if mask is not None:         token_cou...

[View in documentation](modeling_mra.py_docs.md)

### `value_layer`

Occurrences: 5

Context: ...e)             .transpose(1, 2)         )         value_layer = (             self.value(hidden_states)        ...

[View in documentation](modeling_mra.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_mra.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 1

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_mra.py_docs.md)

### `word`

Occurrences: 1

Context: ...(nn.Module):     """Construct the embeddings from word, position and token_type embeddings."""      def ...

[View in documentation](modeling_mra.py_docs.md)

### `word_embeddings`

Occurrences: 5

Context: ... config):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_mra.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ... if mra_cuda_kernel is None:         return torch.zeros_like(query).requires_grad_()      batch_size, num_head...

[View in documentation](modeling_mra.py_docs.md)

