# Keywords: modeling_xlnet.py

**File**: `src/transformers/models/xlnet/modeling_xlnet.py`
**Keywords extracted**: 270

---

## Keyword Index

### `ACT2FN`

Occurrences: 2

Context: ...initialization as init from ...activations import ACT2FN, get_activation from ...generation import Generat...

[View in documentation](modeling_xlnet.py_docs.md)

### `AutoTokenizer`

Occurrences: 5

Context: ...   ```python         >>> from transformers import AutoTokenizer, XLNetLMHeadModel         >>> import torch       ...

[View in documentation](modeling_xlnet.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 3

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_xlnet.py_docs.md)

### `Callable`

Occurrences: 2

Context: ... """  import warnings from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_xlnet.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 7

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_xlnet.py_docs.md)

### `FloatTensor`

Occurrences: 124

Context: ...d_head**0.5)          self.q = nn.Parameter(torch.FloatTensor(config.d_model, self.n_head, self.d_head))       ...

[View in documentation](modeling_xlnet.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...ms`"                 " instead.",                 FutureWarning,             )             use_mems = kwargs["use...

[View in documentation](modeling_xlnet.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ... ACT2FN, get_activation from ...generation import GenerationMixin from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_xlnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...in and Carnegie Mellon University Authors and the HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](modeling_xlnet.py_docs.md)

### `LayerNorm`

Occurrences: 5

Context: ...head, self.d_head))          self.layer_norm = nn.LayerNorm(config.d_model, eps=config.layer_norm_eps)       ...

[View in documentation](modeling_xlnet.py_docs.md)

### `LongTensor`

Occurrences: 20

Context: ...] = None,         start_positions: Optional[torch.LongTensor] = None,         p_mask: Optional[torch.FloatTens...

[View in documentation](modeling_xlnet.py_docs.md)

### `ModelOutput`

Occurrences: 8

Context: ...rt apply_chunking_to_forward from ...utils import ModelOutput, auto_docstring, logging from .configuration_xlne...

[View in documentation](modeling_xlnet.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...or(1, 1, config.d_model))         self.layer = nn.ModuleList([XLNetLayer(config) for _ in range(config.n_layer...

[View in documentation](modeling_xlnet.py_docs.md)

### `NotImplementedError`

Occurrences: 2

Context: ...ntion module of PyTorch >=1.1.0             raise NotImplementedError          self.summary = nn.Identity()         if ...

[View in documentation](modeling_xlnet.py_docs.md)

### `Optional`

Occurrences: 146

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_xlnet.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ...ort GenerationMixin from ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_xlnet.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_xlnet.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...missions and # limitations under the License. """ PyTorch XLNet model. """  import warnings from collection...

[View in documentation](modeling_xlnet.py_docs.md)

### `SoftMax`

Occurrences: 6

Context: ...ing head (scores for each vocabulary token before SoftMax).          `num_predict` corresponds to `target_m...

[View in documentation](modeling_xlnet.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...g.d_model % config.n_head != 0:             raise ValueError(                 f"The hidden size ({config.d_mod...

[View in documentation](modeling_xlnet.py_docs.md)

### `XLNetConfig`

Occurrences: 10

Context: ...cstring, logging from .configuration_xlnet import XLNetConfig   logger = logging.get_logger(__name__)   class X...

[View in documentation](modeling_xlnet.py_docs.md)

### `XLNetFeedForward`

Occurrences: 2

Context: ...uts + (attn_prob,)         return outputs   class XLNetFeedForward(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_xlnet.py_docs.md)

### `XLNetForMultipleChoice`

Occurrences: 3

Context: ...string(     custom_intro="""     Output type of [`XLNetForMultipleChoice`].     """ ) class XLNetForMultipleChoiceOutput(M...

[View in documentation](modeling_xlnet.py_docs.md)

### `XLNetForMultipleChoiceOutput`

Occurrences: 3

Context: ...pe of [`XLNetForMultipleChoice`].     """ ) class XLNetForMultipleChoiceOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_xlnet.py_docs.md)

### `XLNetForQuestionAnswering`

Occurrences: 5

Context: ...string(     custom_intro="""     Output type of [`XLNetForQuestionAnswering`].     """ ) class XLNetForQuestionAnsweringOutpu...

[View in documentation](modeling_xlnet.py_docs.md)

### `XLNetForQuestionAnsweringOutput`

Occurrences: 4

Context: ...of [`XLNetForQuestionAnswering`].     """ ) class XLNetForQuestionAnsweringOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_xlnet.py_docs.md)

### `XLNetForQuestionAnsweringSimple`

Occurrences: 3

Context: ...string(     custom_intro="""     Output type of [`XLNetForQuestionAnsweringSimple`].     """ ) class XLNetForQuestionAnsweringSimpl...

[View in documentation](modeling_xlnet.py_docs.md)

### `XLNetForQuestionAnsweringSimpleOutput`

Occurrences: 3

Context: ...LNetForQuestionAnsweringSimple`].     """ ) class XLNetForQuestionAnsweringSimpleOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_xlnet.py_docs.md)

### `XLNetForSequenceClassification`

Occurrences: 3

Context: ...string(     custom_intro="""     Output type of [`XLNetForSequenceClassification`].     """ ) class XLNetForSequenceClassification...

[View in documentation](modeling_xlnet.py_docs.md)

### `XLNetForSequenceClassificationOutput`

Occurrences: 3

Context: ...XLNetForSequenceClassification`].     """ ) class XLNetForSequenceClassificationOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_xlnet.py_docs.md)

### `XLNetForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class XLNetForTokenClassification(XLNetPreTrainedModel):     def __init__(self, con...

[View in documentation](modeling_xlnet.py_docs.md)

### `XLNetForTokenClassificationOutput`

Occurrences: 4

Context: ...string(     custom_intro="""     Output type of [`XLNetForTokenClassificationOutput`].     """ ) class XLNetForTokenClassificationOut...

[View in documentation](modeling_xlnet.py_docs.md)

### `XLNetLMHeadModel`

Occurrences: 6

Context: ...string(     custom_intro="""     Output type of [`XLNetLMHeadModel`].     """ ) class XLNetLMHeadModelOutput(ModelOu...

[View in documentation](modeling_xlnet.py_docs.md)

### `XLNetLMHeadModelOutput`

Occurrences: 3

Context: ...put type of [`XLNetLMHeadModel`].     """ ) class XLNetLMHeadModelOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_xlnet.py_docs.md)

### `XLNetLayer`

Occurrences: 2

Context: ..._norm(output + inp)         return output   class XLNetLayer(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_xlnet.py_docs.md)

### `XLNetModel`

Occurrences: 17

Context: ...nitializer_range)         elif isinstance(module, XLNetModel):             init.normal_(module.mask_emb, mean=...

[View in documentation](modeling_xlnet.py_docs.md)

### `XLNetModelOutput`

Occurrences: 3

Context: ...   Output type of [`XLNetModel`].     """ ) class XLNetModelOutput(ModelOutput):     r"""     last_hidden_state (`to...

[View in documentation](modeling_xlnet.py_docs.md)

### `XLNetPoolerAnswerClass`

Occurrences: 2

Context: ...ng_xlm.XLMPoolerAnswerClass with XLM->XLNet class XLNetPoolerAnswerClass(nn.Module):     """     Compute SQuAD 2.0 answer ...

[View in documentation](modeling_xlnet.py_docs.md)

### `XLNetPoolerEndLogits`

Occurrences: 2

Context: ...ling_xlm.XLMPoolerEndLogits with XLM->XLNet class XLNetPoolerEndLogits(nn.Module):     """     Compute SQuAD end logits ...

[View in documentation](modeling_xlnet.py_docs.md)

### `XLNetPoolerStartLogits`

Occurrences: 2

Context: ...ng_xlm.XLMPoolerStartLogits with XLM->XLNet class XLNetPoolerStartLogits(nn.Module):     """     Compute SQuAD start logit...

[View in documentation](modeling_xlnet.py_docs.md)

### `XLNetPreTrainedModel`

Occurrences: 9

Context: ...t)          return output   @auto_docstring class XLNetPreTrainedModel(PreTrainedModel):     config: XLNetConfig     bas...

[View in documentation](modeling_xlnet.py_docs.md)

### `XLNetRelativeAttention`

Occurrences: 3

Context: ...g   logger = logging.get_logger(__name__)   class XLNetRelativeAttention(nn.Module):     def __init__(self, config):      ...

[View in documentation](modeling_xlnet.py_docs.md)

### `XLNetSequenceSummary`

Occurrences: 3

Context: ...ling_xlm.XLMSequenceSummary with XLM->XLNet class XLNetSequenceSummary(nn.Module):     r"""     Compute a single vector ...

[View in documentation](modeling_xlnet.py_docs.md)

### `__init__`

Occurrences: 28

Context: ... class XLNetRelativeAttention(nn.Module):     def __init__(self, config):         super().__init__()        ...

[View in documentation](modeling_xlnet.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...fix = "transformer"      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights....

[View in documentation](modeling_xlnet.py_docs.md)

### `_reorder_cache`

Occurrences: 1

Context: ....attentions,         )      @staticmethod     def _reorder_cache(mems: list[torch.Tensor], beam_idx: torch.Tensor)...

[View in documentation](modeling_xlnet.py_docs.md)

### `activation_function`

Occurrences: 3

Context: ...ance(config.ff_activation, str):             self.activation_function = ACT2FN[config.ff_activation]         else:     ...

[View in documentation](modeling_xlnet.py_docs.md)

### `activation_string`

Occurrences: 3

Context: ....Linear(config.hidden_size, num_classes)          activation_string = getattr(config, "summary_activation", None)    ...

[View in documentation](modeling_xlnet.py_docs.md)

### `add_special_tokens`

Occurrences: 4

Context: ... tokenizer.encode("Hello, my dog is very <mask>", add_special_tokens=False)         ... ).unsqueeze(         ...     0...

[View in documentation](modeling_xlnet.py_docs.md)

### `answer_class`

Occurrences: 3

Context: ...ogits = XLNetPoolerEndLogits(config)         self.answer_class = XLNetPoolerAnswerClass(config)          # Initi...

[View in documentation](modeling_xlnet.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 3

Context: ...port PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_xlnet.py_docs.md)

### `att_stream`

Occurrences: 2

Context: ...    attentions = tuple(                     tuple(att_stream.permute(2, 3, 0, 1).contiguous() for att_stream i...

[View in documentation](modeling_xlnet.py_docs.md)

### `attention_mask`

Occurrences: 43

Context: ...input_ids: Optional[torch.Tensor] = None,         attention_mask: Optional[torch.Tensor] = None,         mems: Opt...

[View in documentation](modeling_xlnet.py_docs.md)

### `attn_mask`

Occurrences: 27

Context: ...,         k_head_r,         seg_mat=None,         attn_mask=None,         output_attentions=False,     ):    ...

[View in documentation](modeling_xlnet.py_docs.md)

### `attn_mask_g`

Occurrences: 6

Context: ...       h,         g,         attn_mask_h,         attn_mask_g,         r,         seg_mat,         mems=None,  ...

[View in documentation](modeling_xlnet.py_docs.md)

### `attn_mask_h`

Occurrences: 6

Context: ...ward(         self,         h,         g,         attn_mask_h,         attn_mask_g,         r,         seg_mat,...

[View in documentation](modeling_xlnet.py_docs.md)

### `attn_out`

Occurrences: 6

Context: ...-attention projection (back to `d_model`)         attn_out = torch.einsum("ibnd,hnd->ibh", attn_vec, self.o)...

[View in documentation](modeling_xlnet.py_docs.md)

### `attn_prob`

Occurrences: 8

Context: ...tn_mask)          # attention probability         attn_prob = nn.functional.softmax(attn_score, dim=3)       ...

[View in documentation](modeling_xlnet.py_docs.md)

### `attn_prob_g`

Occurrences: 3

Context: ...utput_attentions:                     attn_vec_g, attn_prob_g = attn_vec_g                  attn_vec_g = torch....

[View in documentation](modeling_xlnet.py_docs.md)

### `attn_prob_h`

Occurrences: 2

Context: ...if output_attentions:                 attn_vec_h, attn_prob_h = attn_vec_h              # post processing      ...

[View in documentation](modeling_xlnet.py_docs.md)

### `attn_score`

Occurrences: 8

Context: ...erge attention scores and perform masking         attn_score = (ac + bd + ef) * self.scale         if attn_mas...

[View in documentation](modeling_xlnet.py_docs.md)

### `attn_type`

Occurrences: 11

Context: ...elf.same_length = config.same_length         self.attn_type = config.attn_type         self.bi_data = config....

[View in documentation](modeling_xlnet.py_docs.md)

### `attn_vec`

Occurrences: 9

Context: ...ut(attn_prob)          # attention output         attn_vec = torch.einsum("bnij,jbnd->ibnd", attn_prob, v_he...

[View in documentation](modeling_xlnet.py_docs.md)

### `attn_vec_g`

Occurrences: 9

Context: ...>lbnd", q_head_g, target_mapping)                 attn_vec_g = self.rel_attn_core(                     q_head_...

[View in documentation](modeling_xlnet.py_docs.md)

### `attn_vec_h`

Occurrences: 4

Context: ....q)              # core attention ops             attn_vec_h = self.rel_attn_core(                 q_head_h,  ...

[View in documentation](modeling_xlnet.py_docs.md)

### `auto_docstring`

Occurrences: 23

Context: ...king_to_forward from ...utils import ModelOutput, auto_docstring, logging from .configuration_xlnet import XLNetCo...

[View in documentation](modeling_xlnet.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...del(PreTrainedModel):     config: XLNetConfig     base_model_prefix = "transformer"      @torch.no_grad()     def _in...

[View in documentation](modeling_xlnet.py_docs.md)

### `batch_size`

Occurrences: 56

Context: ...    hidden_states (`torch.FloatTensor` of shape `(batch_size, seq_len, hidden_size)`):                 The fin...

[View in documentation](modeling_xlnet.py_docs.md)

### `beam_idx`

Occurrences: 3

Context: ...     def _reorder_cache(mems: list[torch.Tensor], beam_idx: torch.Tensor) -> list[torch.Tensor]:         """...

[View in documentation](modeling_xlnet.py_docs.md)

### `beam_sample`

Occurrences: 1

Context: ...Model.beam_search`] or         [`~PreTrainedModel.beam_sample`] is called. This is required to match `mems` wit...

[View in documentation](modeling_xlnet.py_docs.md)

### `beam_search`

Occurrences: 1

Context: ...o re-order the `mems` cache if [`~PreTrainedModel.beam_search`] or         [`~PreTrainedModel.beam_sample`] is ...

[View in documentation](modeling_xlnet.py_docs.md)

### `bi_data`

Occurrences: 3

Context: ...   self.attn_type = config.attn_type         self.bi_data = config.bi_data         self.clamp_len = config....

[View in documentation](modeling_xlnet.py_docs.md)

### `bwd_pos_emb`

Occurrences: 3

Context: ...(fwd_pos_seq, inv_freq, bsz // 2)                 bwd_pos_emb = self.positional_embedding(bwd_pos_seq, inv_freq...

[View in documentation](modeling_xlnet.py_docs.md)

### `bwd_pos_seq`

Occurrences: 5

Context: ...end, -1.0, dtype=torch.int64).float()             bwd_pos_seq = torch.arange(-beg, -end, 1.0, dtype=torch.int64...

[View in documentation](modeling_xlnet.py_docs.md)

### `cache_mem`

Occurrences: 2

Context: ...ask.triu_(mlen + 1)          return mask      def cache_mem(self, curr_out, prev_mem):         # cache hidden...

[View in documentation](modeling_xlnet.py_docs.md)

### `cat_ids`

Occurrences: 3

Context: ... dtype=torch.long, device=device)                 cat_ids = torch.cat([mem_pad, token_type_ids], dim=0)    ...

[View in documentation](modeling_xlnet.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 4

Context: ...dropout = nn.Dropout(config.dropout)         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_xlnet.py_docs.md)

### `clamp_len`

Occurrences: 10

Context: ...       self.bi_data = config.bi_data         self.clamp_len = config.clamp_len         self.n_layer = config....

[View in documentation](modeling_xlnet.py_docs.md)

### `classification`

Occurrences: 11

Context: ...:     """     Compute SQuAD 2.0 answer class from classification and start tokens hidden states.      Args:       ...

[View in documentation](modeling_xlnet.py_docs.md)

### `cls_index`

Occurrences: 28

Context: ...tions: Optional[torch.LongTensor] = None,         cls_index: Optional[torch.LongTensor] = None,     ) -> torc...

[View in documentation](modeling_xlnet.py_docs.md)

### `cls_logits`

Occurrences: 10

Context: ... on end_feature so that we can obtain one single `cls_logits` for each sample.         hsz = hidden_states.sha...

[View in documentation](modeling_xlnet.py_docs.md)

### `cls_loss`

Occurrences: 2

Context: ..._fct_cls = nn.BCEWithLogitsLoss()                 cls_loss = loss_fct_cls(cls_logits, is_impossible)        ...

[View in documentation](modeling_xlnet.py_docs.md)

### `cls_token_state`

Occurrences: 3

Context: ...d(-1, -1, hsz)  # shape (bsz, 1, hsz)             cls_token_state = hidden_states.gather(-2, cls_index).squeeze(-2)...

[View in documentation](modeling_xlnet.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ..."" PyTorch XLNet model. """  import warnings from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_xlnet.py_docs.md)

### `configuration_xlnet`

Occurrences: 1

Context: ...import ModelOutput, auto_docstring, logging from .configuration_xlnet import XLNetConfig   logger = logging.get_logger(...

[View in documentation](modeling_xlnet.py_docs.md)

### `create_mask`

Occurrences: 2

Context: ...    self.word_embedding = new_embeddings      def create_mask(self, qlen, mlen):         """         Creates ca...

[View in documentation](modeling_xlnet.py_docs.md)

### `curr_out`

Occurrences: 5

Context: ... 1)          return mask      def cache_mem(self, curr_out, prev_mem):         # cache hidden states into me...

[View in documentation](modeling_xlnet.py_docs.md)

### `custom_intro`

Occurrences: 10

Context: ...tializer_range)   @dataclass @auto_docstring(     custom_intro="""     Output type of [`XLNetModel`].     """ ) ...

[View in documentation](modeling_xlnet.py_docs.md)

### `d_head`

Occurrences: 12

Context: ...         self.n_head = config.n_head         self.d_head = config.d_head         self.d_model = config.d_m...

[View in documentation](modeling_xlnet.py_docs.md)

### `d_inner`

Occurrences: 2

Context: ...  self.layer_1 = nn.Linear(config.d_model, config.d_inner)         self.layer_2 = nn.Linear(config.d_inner,...

[View in documentation](modeling_xlnet.py_docs.md)

### `d_model`

Occurrences: 23

Context: ...g):         super().__init__()          if config.d_model % config.n_head != 0:             raise ValueErro...

[View in documentation](modeling_xlnet.py_docs.md)

### `data_mask`

Occurrences: 11

Context: ...s not None and perm_mask is not None:             data_mask = input_mask[None] + perm_mask         elif input...

[View in documentation](modeling_xlnet.py_docs.md)

### `dataclass`

Occurrences: 8

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_xlnet.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...arnings from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_xlnet.py_docs.md)

### `dtype_float`

Occurrences: 3

Context: ...t None else 0         klen = mlen + qlen          dtype_float = self.dtype         device = self.device        ...

[View in documentation](modeling_xlnet.py_docs.md)

### `dummy_token`

Occurrences: 3

Context: ...effective_batch_size = input_ids.shape[0]         dummy_token = torch.zeros((effective_batch_size, 1), dtype=to...

[View in documentation](modeling_xlnet.py_docs.md)

### `effective_batch_size`

Occurrences: 4

Context: ...en at the end (no attention on this one)          effective_batch_size = input_ids.shape[0]         dummy_token = torch....

[View in documentation](modeling_xlnet.py_docs.md)

### `end_feature`

Occurrences: 1

Context: ...wer class.         """         # No dependency on end_feature so that we can obtain one single `cls_logits` for...

[View in documentation](modeling_xlnet.py_docs.md)

### `end_log_probs`

Occurrences: 2

Context: ...t_states=start_states, p_mask=p_mask)             end_log_probs = nn.functional.softmax(end_logits, dim=1)  # sha...

[View in documentation](modeling_xlnet.py_docs.md)

### `end_logits`

Occurrences: 16

Context: ...:         Span-start scores (before SoftMax).     end_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_xlnet.py_docs.md)

### `end_loss`

Occurrences: 5

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_xlnet.py_docs.md)

### `end_n_top`

Occurrences: 10

Context: ...f shape `(batch_size, config.start_n_top * config.end_n_top)`, *optional*, returned if `start_positions` or `...

[View in documentation](modeling_xlnet.py_docs.md)

### `end_positions`

Occurrences: 21

Context: ...ptional*, returned if both `start_positions` and `end_positions` are provided):         Classification loss as th...

[View in documentation](modeling_xlnet.py_docs.md)

### `end_top_index`

Occurrences: 8

Context: ...nd token possibilities         (beam-search).     end_top_index (`torch.LongTensor` of shape `(batch_size, config...

[View in documentation](modeling_xlnet.py_docs.md)

### `end_top_log_probs`

Occurrences: 8

Context: ..._top start token possibilities (beam-search).     end_top_log_probs (`torch.FloatTensor` of shape `(batch_size, confi...

[View in documentation](modeling_xlnet.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...dden_states_expanded = hidden_states.unsqueeze(2).expand_as(                 start_states             )  # sh...

[View in documentation](modeling_xlnet.py_docs.md)

### `ff_activation`

Occurrences: 3

Context: ...pout(config.dropout)         if isinstance(config.ff_activation, str):             self.activation_function = ACT...

[View in documentation](modeling_xlnet.py_docs.md)

### `ff_chunk`

Occurrences: 3

Context: ...= apply_chunking_to_forward(                 self.ff_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_xlnet.py_docs.md)

### `first_dropout`

Occurrences: 3

Context: ...ctivation_string else nn.Identity()          self.first_dropout = nn.Identity()         if hasattr(config, "summa...

[View in documentation](modeling_xlnet.py_docs.md)

### `flat_attention_mask`

Occurrences: 2

Context: ...) if token_type_ids is not None else None         flat_attention_mask = attention_mask.view(-1, attention_mask.size(-1)...

[View in documentation](modeling_xlnet.py_docs.md)

### `flat_input_ids`

Occurrences: 2

Context: ... is not None else inputs_embeds.shape[1]          flat_input_ids = input_ids.view(-1, input_ids.size(-1)) if input...

[View in documentation](modeling_xlnet.py_docs.md)

### `flat_input_mask`

Occurrences: 2

Context: ...) if attention_mask is not None else None         flat_input_mask = input_mask.view(-1, input_mask.size(-1)) if inp...

[View in documentation](modeling_xlnet.py_docs.md)

### `flat_inputs_embeds`

Occurrences: 2

Context: ...(-1)) if input_mask is not None else None         flat_inputs_embeds = (             inputs_embeds.view(-1, inputs_emb...

[View in documentation](modeling_xlnet.py_docs.md)

### `flat_token_type_ids`

Occurrences: 2

Context: ...e(-1)) if input_ids is not None else None         flat_token_type_ids = token_type_ids.view(-1, token_type_ids.size(-1)...

[View in documentation](modeling_xlnet.py_docs.md)

### `forward`

Occurrences: 24

Context: ...er_norm(attn_out)          return output      def forward(         self,         h,         g,         attn...

[View in documentation](modeling_xlnet.py_docs.md)

### `freq_seq`

Occurrences: 2

Context: ...   # create relative positional encoding.         freq_seq = torch.arange(0, self.d_model, 2.0, dtype=torch....

[View in documentation](modeling_xlnet.py_docs.md)

### `from`

Occurrences: 31

Context: ...se. """ PyTorch XLNet model. """  import warnings from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_xlnet.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("xlnet/xlnet-large-cased")         >>> model = XL...

[View in documentation](modeling_xlnet.py_docs.md)

### `full_like`

Occurrences: 1

Context: ..._index is None:                 cls_index = torch.full_like(                     hidden_states[..., :1, :],  ...

[View in documentation](modeling_xlnet.py_docs.md)

### `fwd_pos_emb`

Occurrences: 3

Context: ...              if bsz is not None:                 fwd_pos_emb = self.positional_embedding(fwd_pos_seq, inv_freq...

[View in documentation](modeling_xlnet.py_docs.md)

### `fwd_pos_seq`

Occurrences: 9

Context: ...tn_type}.")          if self.bi_data:             fwd_pos_seq = torch.arange(beg, end, -1.0, dtype=torch.int64)...

[View in documentation](modeling_xlnet.py_docs.md)

### `get_activation`

Occurrences: 2

Context: ...zation as init from ...activations import ACT2FN, get_activation from ...generation import GenerationMixin from .....

[View in documentation](modeling_xlnet.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.word_embedding      de...

[View in documentation](modeling_xlnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ation_xlnet import XLNetConfig   logger = logging.get_logger(__name__)   class XLNetRelativeAttention(nn.Modul...

[View in documentation](modeling_xlnet.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.lm_loss      def set_o...

[View in documentation](modeling_xlnet.py_docs.md)

### `hidden_dim`

Occurrences: 1

Context: ...tputs, we transpose back here to shape [bsz, len, hidden_dim] (cf. beginning of forward() method)         outp...

[View in documentation](modeling_xlnet.py_docs.md)

### `hidden_size`

Occurrences: 26

Context: ...nfig used by the model, will be used to grab the `hidden_size` of the model.     """      def __init__(self, co...

[View in documentation](modeling_xlnet.py_docs.md)

### `hidden_states`

Occurrences: 67

Context: ...g.hidden_size, 1)      def forward(         self, hidden_states: torch.FloatTensor, p_mask: Optional[torch.FloatT...

[View in documentation](modeling_xlnet.py_docs.md)

### `hidden_states_expanded`

Occurrences: 2

Context: ... shape (bsz, slen, start_n_top, hsz)              hidden_states_expanded = hidden_states.unsqueeze(2).expand_as(          ...

[View in documentation](modeling_xlnet.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_xlnet.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_xlnet.py_docs.md)

### `index_select`

Occurrences: 5

Context: ...       # x = x[:, 0:klen, :, :]         x = torch.index_select(x, 1, torch.arange(klen, device=x.device, dtype=t...

[View in documentation](modeling_xlnet.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN, get_ac...

[View in documentation](modeling_xlnet.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ...    init.normal_(param, mean=0.0, std=self.config.initializer_range)         elif isinstance(module, XLNetModel):    ...

[View in documentation](modeling_xlnet.py_docs.md)

### `inp_q`

Occurrences: 2

Context: ...], bsz, -1)             # else:  # We removed the inp_q input which was same as target mapping           ...

[View in documentation](modeling_xlnet.py_docs.md)

### `inp_q_ext`

Occurrences: 3

Context: ...hich was same as target mapping             #     inp_q_ext = inp_q[:, :, None]             #     word_emb_q ...

[View in documentation](modeling_xlnet.py_docs.md)

### `input_ids`

Occurrences: 70

Context: ...past given to this model should not be passed as `input_ids` as they have         already been computed.     ...

[View in documentation](modeling_xlnet.py_docs.md)

### `input_mask`

Occurrences: 47

Context: ..._type_ids: Optional[torch.Tensor] = None,         input_mask: Optional[torch.Tensor] = None,         inputs_em...

[View in documentation](modeling_xlnet.py_docs.md)

### `inputs_embeds`

Occurrences: 34

Context: ...nput_mask: Optional[torch.Tensor] = None,         inputs_embeds: Optional[torch.Tensor] = None,         use_mems:...

[View in documentation](modeling_xlnet.py_docs.md)

### `inv_freq`

Occurrences: 8

Context: ...taticmethod     def positional_embedding(pos_seq, inv_freq, bsz=None):         sinusoid_inp = torch.einsum("...

[View in documentation](modeling_xlnet.py_docs.md)

### `is_impossible`

Occurrences: 7

Context: ...on loss as the sum of start token, end token (and is_impossible if provided) classification         losses.     s...

[View in documentation](modeling_xlnet.py_docs.md)

### `k_head_h`

Occurrences: 8

Context: ..._attn_core(         self,         q_head,         k_head_h,         v_head_h,         k_head_r,         seg_...

[View in documentation](modeling_xlnet.py_docs.md)

### `k_head_r`

Occurrences: 8

Context: ...head,         k_head_h,         v_head_h,         k_head_r,         seg_mat=None,         attn_mask=None,   ...

[View in documentation](modeling_xlnet.py_docs.md)

### `last_dropout`

Occurrences: 3

Context: ...opout(config.summary_first_dropout)          self.last_dropout = nn.Identity()         if hasattr(config, "summa...

[View in documentation](modeling_xlnet.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...class XLNetModelOutput(ModelOutput):     r"""     last_hidden_state (`torch.FloatTensor` of shape `(batch_size, num_p...

[View in documentation](modeling_xlnet.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ... if output_hidden_states else None         for i, layer_module in enumerate(self.layer):             if use_mems...

[View in documentation](modeling_xlnet.py_docs.md)

### `layer_norm`

Occurrences: 4

Context: ...ensor(2, self.n_head, self.d_head))          self.layer_norm = nn.LayerNorm(config.d_model, eps=config.layer_n...

[View in documentation](modeling_xlnet.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ...er_norm = nn.LayerNorm(config.d_model, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.dropout...

[View in documentation](modeling_xlnet.py_docs.md)

### `layer_past`

Occurrences: 5

Context: ..._values:             model_inputs["mems"] = tuple(layer_past[:-offset, :, :] for layer_past in past_key_values...

[View in documentation](modeling_xlnet.py_docs.md)

### `lm_loss`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_loss.weight": "transformer.word_embedding.weight"}    ...

[View in documentation](modeling_xlnet.py_docs.md)

### `logits_proj`

Occurrences: 4

Context: ...mmary = XLNetSequenceSummary(config)         self.logits_proj = nn.Linear(config.d_model, config.num_labels)   ...

[View in documentation](modeling_xlnet.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ...      return_dict: Optional[bool] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_xlnet.py_docs.md)

### `loss_fct`

Occurrences: 19

Context: ...one:             # Flatten the tokens             loss_fct = CrossEntropyLoss()             loss = loss_fct(...

[View in documentation](modeling_xlnet.py_docs.md)

### `loss_fct_cls`

Occurrences: 2

Context: ...t_positions, cls_index=cls_index)                 loss_fct_cls = nn.BCEWithLogitsLoss()                 cls_loss...

[View in documentation](modeling_xlnet.py_docs.md)

### `mask_emb`

Occurrences: 4

Context: ...ule, XLNetModel):             init.normal_(module.mask_emb, mean=0.0, std=self.config.initializer_range)   @...

[View in documentation](modeling_xlnet.py_docs.md)

### `mask_lo`

Occurrences: 2

Context: ....device)         if self.same_length:             mask_lo = mask[:, :qlen].tril(-1)             mask.triu_(...

[View in documentation](modeling_xlnet.py_docs.md)

### `mem_len`

Occurrences: 9

Context: ...):         super().__init__(config)          self.mem_len = config.mem_len         self.reuse_len = config....

[View in documentation](modeling_xlnet.py_docs.md)

### `mem_pad`

Occurrences: 2

Context: ...seg_mat`             if mlen > 0:                 mem_pad = torch.zeros([mlen, bsz], dtype=torch.long, devi...

[View in documentation](modeling_xlnet.py_docs.md)

### `mems_mask`

Occurrences: 2

Context: ...ended to             if mlen > 0:                 mems_mask = torch.zeros([data_mask.shape[0], mlen, bsz]).to...

[View in documentation](modeling_xlnet.py_docs.md)

### `model_inputs`

Occurrences: 5

Context: ...)         target_mapping[:, 0, -1] = 1.0          model_inputs = {             "input_ids": input_ids,          ...

[View in documentation](modeling_xlnet.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_xlnet.py_docs.md)

### `modeling_xlm`

Occurrences: 4

Context: ... output_x   # Copied from transformers.models.xlm.modeling_xlm.XLMPoolerStartLogits with XLM->XLNet class XLNetP...

[View in documentation](modeling_xlnet.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_xlnet.py_docs.md)

### `n_head`

Occurrences: 13

Context: ...().__init__()          if config.d_model % config.n_head != 0:             raise ValueError(              ...

[View in documentation](modeling_xlnet.py_docs.md)

### `n_layer`

Occurrences: 3

Context: ...   self.clamp_len = config.clamp_len         self.n_layer = config.n_layer          self.word_embedding = n...

[View in documentation](modeling_xlnet.py_docs.md)

### `n_layers`

Occurrences: 14

Context: ...mems (`list[torch.FloatTensor]` of length `config.n_layers`):         Contains pre-computed hidden-states. C...

[View in documentation](modeling_xlnet.py_docs.md)

### `new_embeddings`

Occurrences: 4

Context: ...ord_embedding      def set_input_embeddings(self, new_embeddings):         self.word_embedding = new_embeddings   ...

[View in documentation](modeling_xlnet.py_docs.md)

### `new_mem`

Occurrences: 3

Context: ...e and `mem_len` is defined, the model             new_mem = curr_out[cutoff:]         else:             new...

[View in documentation](modeling_xlnet.py_docs.md)

### `new_mems`

Occurrences: 6

Context: ...         pos_emb = self.dropout(pos_emb)          new_mems = ()         if mems is None:             mems = ...

[View in documentation](modeling_xlnet.py_docs.md)

### `next_token_logits`

Occurrences: 2

Context: ..._mask, target_mapping=target_mapping)         >>> next_token_logits = outputs[         ...     0         ... ]  # Out...

[View in documentation](modeling_xlnet.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...    base_model_prefix = "transformer"      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_xlnet.py_docs.md)

### `non_tgt_mask`

Occurrences: 7

Context: ...t)          if attn_mask is not None:             non_tgt_mask = -torch.eye(qlen).to(attn_mask)             if m...

[View in documentation](modeling_xlnet.py_docs.md)

### `num_choices`

Occurrences: 10

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, num_choices)`):         *num_choices* is the second dimension...

[View in documentation](modeling_xlnet.py_docs.md)

### `num_classes`

Occurrences: 4

Context: ...labels and config.num_labels > 0:                 num_classes = config.num_labels             else:            ...

[View in documentation](modeling_xlnet.py_docs.md)

### `num_labels`

Occurrences: 24

Context: ...) -- If `True`, the projection outputs to `config.num_labels` classes               (otherwise to `config.hidd...

[View in documentation](modeling_xlnet.py_docs.md)

### `num_predict`

Occurrences: 16

Context: ...state (`torch.FloatTensor` of shape `(batch_size, num_predict, hidden_size)`):         Sequence of hidden-state...

[View in documentation](modeling_xlnet.py_docs.md)

### `one_hot`

Occurrences: 1

Context: ...e, :]).long()             seg_mat = nn.functional.one_hot(seg_mat, num_classes=2).to(dtype_float)         e...

[View in documentation](modeling_xlnet.py_docs.md)

### `output_attentions`

Occurrences: 48

Context: ...    seg_mat=None,         attn_mask=None,         output_attentions=False,     ):         """Core relative positional...

[View in documentation](modeling_xlnet.py_docs.md)

### `output_g`

Occurrences: 21

Context: ..._vec_g              # post processing             output_g = self.post_attention(g, attn_vec_g)             ...

[View in documentation](modeling_xlnet.py_docs.md)

### `output_h`

Occurrences: 19

Context: ..._vec_h              # post processing             output_h = self.post_attention(h, attn_vec_h)             ...

[View in documentation](modeling_xlnet.py_docs.md)

### `output_hidden_states`

Occurrences: 27

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_xlnet.py_docs.md)

### `output_x`

Occurrences: 4

Context: ...re         return outputs      def ff_chunk(self, output_x):         output_x = self.ff(output_x)         re...

[View in documentation](modeling_xlnet.py_docs.md)

### `p_mask`

Occurrences: 27

Context: ...(         self, hidden_states: torch.FloatTensor, p_mask: Optional[torch.FloatTensor] = None     ) -> torc...

[View in documentation](modeling_xlnet.py_docs.md)

### `past_key_values`

Occurrences: 4

Context: ...ef prepare_inputs_for_generation(self, input_ids, past_key_values=None, use_mems=None, **kwargs):         # Overwri...

[View in documentation](modeling_xlnet.py_docs.md)

### `perm_mask`

Occurrences: 60

Context: ...     mems: Optional[torch.Tensor] = None,         perm_mask: Optional[torch.Tensor] = None,         target_ma...

[View in documentation](modeling_xlnet.py_docs.md)

### `pos_emb`

Occurrences: 15

Context: ...orch.einsum("i,d->id", pos_seq, inv_freq)         pos_emb = torch.cat([torch.sin(sinusoid_inp), torch.cos(s...

[View in documentation](modeling_xlnet.py_docs.md)

### `pos_seq`

Occurrences: 2

Context: ...)      @staticmethod     def positional_embedding(pos_seq, inv_freq, bsz=None):         sinusoid_inp = torc...

[View in documentation](modeling_xlnet.py_docs.md)

### `positional_embedding`

Occurrences: 6

Context: ...eturn new_mem.detach()      @staticmethod     def positional_embedding(pos_seq, inv_freq, bsz=None):         sinusoid_in...

[View in documentation](modeling_xlnet.py_docs.md)

### `post_attention`

Occurrences: 4

Context: ...bn", attn_prob)          return attn_vec      def post_attention(self, h, attn_vec, residual=True):         """Pos...

[View in documentation](modeling_xlnet.py_docs.md)

### `post_init`

Occurrences: 7

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_xlnet.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 2

Context: ...):         self.lm_loss = new_embeddings      def prepare_inputs_for_generation(self, input_ids, past_key_values=None, use_mems=N...

[View in documentation](modeling_xlnet.py_docs.md)

### `prev_mem`

Occurrences: 3

Context: ...   return mask      def cache_mem(self, curr_out, prev_mem):         # cache hidden states into memory.     ...

[View in documentation](modeling_xlnet.py_docs.md)

### `previous`

Occurrences: 9

Context: ...model will use the hidden             states from previous forward passes to compute attention, which can si...

[View in documentation](modeling_xlnet.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_xlnet.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_xlnet.py_docs.md)

### `q_head`

Occurrences: 4

Context: ...n x      def rel_attn_core(         self,         q_head,         k_head_h,         v_head_h,         k_he...

[View in documentation](modeling_xlnet.py_docs.md)

### `q_head_g`

Occurrences: 5

Context: ...            # query-stream query head             q_head_g = torch.einsum("ibh,hnd->ibnd", g, self.q)       ...

[View in documentation](modeling_xlnet.py_docs.md)

### `q_head_h`

Occurrences: 4

Context: ...          # content-stream query head             q_head_h = torch.einsum("ibh,hnd->ibnd", h, self.q)       ...

[View in documentation](modeling_xlnet.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...elf.transformer = XLNetModel(config)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_xlnet.py_docs.md)

### `r_r_bias`

Occurrences: 3

Context: ...d_model, self.n_head, self.d_head))          self.r_r_bias = nn.Parameter(torch.FloatTensor(self.n_head, sel...

[View in documentation](modeling_xlnet.py_docs.md)

### `r_s_bias`

Occurrences: 3

Context: ...oatTensor(self.n_head, self.d_head))         self.r_s_bias = nn.Parameter(torch.FloatTensor(self.n_head, sel...

[View in documentation](modeling_xlnet.py_docs.md)

### `r_w_bias`

Occurrences: 3

Context: ...oatTensor(self.n_head, self.d_head))         self.r_w_bias = nn.Parameter(torch.FloatTensor(self.n_head, sel...

[View in documentation](modeling_xlnet.py_docs.md)

### `rel_attn`

Occurrences: 2

Context: ... config):         super().__init__()         self.rel_attn = XLNetRelativeAttention(config)         self.ff ...

[View in documentation](modeling_xlnet.py_docs.md)

### `rel_attn_core`

Occurrences: 5

Context: ... x = x[:, :, :, :klen]          return x      def rel_attn_core(         self,         q_head,         k_head_h, ...

[View in documentation](modeling_xlnet.py_docs.md)

### `rel_shift`

Occurrences: 1

Context: ...ropout(config.dropout)      @staticmethod     def rel_shift(x, klen=-1):         """perform relative shift to...

[View in documentation](modeling_xlnet.py_docs.md)

### `rel_shift_bnij`

Occurrences: 2

Context: ...ng))          return x      @staticmethod     def rel_shift_bnij(x, klen=-1):         x_size = x.shape          x ...

[View in documentation](modeling_xlnet.py_docs.md)

### `relative_positional_encoding`

Occurrences: 2

Context: ...and(-1, bsz, -1)          return pos_emb      def relative_positional_encoding(self, qlen, klen, bsz=None):         # create rel...

[View in documentation](modeling_xlnet.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ...        logits = self.logits_proj(output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_xlnet.py_docs.md)

### `return_dict`

Occurrences: 48

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         **kwargs,  # dele...

[View in documentation](modeling_xlnet.py_docs.md)

### `reuse_len`

Occurrences: 5

Context: ...       self.mem_len = config.mem_len         self.reuse_len = config.reuse_len         self.d_model = config....

[View in documentation](modeling_xlnet.py_docs.md)

### `same_length`

Occurrences: 7

Context: ...       self.d_model = config.d_model         self.same_length = config.same_length         self.attn_type = con...

[View in documentation](modeling_xlnet.py_docs.md)

### `seg_embed`

Occurrences: 3

Context: ...oatTensor(self.n_head, self.d_head))         self.seg_embed = nn.Parameter(torch.FloatTensor(2, self.n_head, ...

[View in documentation](modeling_xlnet.py_docs.md)

### `seg_mat`

Occurrences: 21

Context: ...ad_h,         v_head_h,         k_head_r,         seg_mat=None,         attn_mask=None,         output_atte...

[View in documentation](modeling_xlnet.py_docs.md)

### `seq_len`

Occurrences: 8

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, seq_len, hidden_size)`):                 The final hidden...

[View in documentation](modeling_xlnet.py_docs.md)

### `seq_len_dim`

Occurrences: 3

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1      def forward(         self,         outpu...

[View in documentation](modeling_xlnet.py_docs.md)

### `seq_length`

Occurrences: 2

Context: ..., dtype=torch.float         ... )  # Shape [1, 1, seq_length] => let's predict one token         >>> target_ma...

[View in documentation](modeling_xlnet.py_docs.md)

### `sequence`

Occurrences: 11

Context: ...ule):     """     Compute SQuAD start logits from sequence hidden states.      Args:         config ([`XLNet...

[View in documentation](modeling_xlnet.py_docs.md)

### `sequence_length`

Occurrences: 42

Context: ...None`, then `num_predict`         corresponds to `sequence_length`.     mems (`list[torch.FloatTensor]` of length `...

[View in documentation](modeling_xlnet.py_docs.md)

### `sequence_output`

Occurrences: 4

Context: ...      return_dict=return_dict,         )          sequence_output = outputs[0]          logits = self.classifier(se...

[View in documentation](modeling_xlnet.py_docs.md)

### `sequence_summary`

Occurrences: 4

Context: ...elf.transformer = XLNetModel(config)         self.sequence_summary = XLNetSequenceSummary(config)         self.logit...

[View in documentation](modeling_xlnet.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...elf):         return self.word_embedding      def set_input_embeddings(self, new_embeddings):         self.word_embeddin...

[View in documentation](modeling_xlnet.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...dings(self):         return self.lm_loss      def set_output_embeddings(self, new_embeddings):         self.lm_loss = new...

[View in documentation](modeling_xlnet.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_xlnet.py_docs.md)

### `sinusoid_inp`

Occurrences: 3

Context: ...l_embedding(pos_seq, inv_freq, bsz=None):         sinusoid_inp = torch.einsum("i,d->id", pos_seq, inv_freq)     ...

[View in documentation](modeling_xlnet.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...]         # Only compute necessary logits         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_xlnet.py_docs.md)

### `start_log_probs`

Occurrences: 3

Context: ...bsz, slen, hsz = hidden_states.size()             start_log_probs = nn.functional.softmax(start_logits, dim=-1)  # ...

[View in documentation](modeling_xlnet.py_docs.md)

### `start_logits`

Occurrences: 15

Context: ...ross-Entropy for the start and end positions.     start_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_xlnet.py_docs.md)

### `start_loss`

Occurrences: 5

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_xlnet.py_docs.md)

### `start_n_top`

Occurrences: 20

Context: ...`torch.FloatTensor` of shape `(batch_size, config.start_n_top)`, *optional*, returned if `start_positions` or `...

[View in documentation](modeling_xlnet.py_docs.md)

### `start_positions`

Occurrences: 45

Context: ...ates: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         p_mas...

[View in documentation](modeling_xlnet.py_docs.md)

### `start_states`

Occurrences: 27

Context: ...        hidden_states: torch.FloatTensor,         start_states: Optional[torch.FloatTensor] = None,         star...

[View in documentation](modeling_xlnet.py_docs.md)

### `start_top_index`

Occurrences: 7

Context: ..._top start token possibilities (beam-search).     start_top_index (`torch.LongTensor` of shape `(batch_size, config...

[View in documentation](modeling_xlnet.py_docs.md)

### `start_top_index_exp`

Occurrences: 2

Context: ...        )  # shape (bsz, start_n_top)             start_top_index_exp = start_top_index.unsqueeze(-1).expand(-1, -1, hs...

[View in documentation](modeling_xlnet.py_docs.md)

### `start_top_log_probs`

Occurrences: 6

Context: ...e if provided) classification         losses.     start_top_log_probs (`torch.FloatTensor` of shape `(batch_size, confi...

[View in documentation](modeling_xlnet.py_docs.md)

### `summary_activation`

Occurrences: 2

Context: ...herwise to `config.hidden_size`).             - **summary_activation** (`Optional[str]`) -- Set to `"tanh"` to add a t...

[View in documentation](modeling_xlnet.py_docs.md)

### `summary_first_dropout`

Occurrences: 4

Context: ...or `None` will add no activation.             - **summary_first_dropout** (`float`) -- Optional dropout probability befor...

[View in documentation](modeling_xlnet.py_docs.md)

### `summary_last_dropout`

Occurrences: 4

Context: ...re the projection and activation.             - **summary_last_dropout** (`float`)-- Optional dropout probability after ...

[View in documentation](modeling_xlnet.py_docs.md)

### `summary_proj_to_labels`

Occurrences: 3

Context: ...tion after the vector extraction.             - **summary_proj_to_labels** (`bool`) -- If `True`, the projection outputs t...

[View in documentation](modeling_xlnet.py_docs.md)

### `summary_type`

Occurrences: 10

Context: ...for the default values it uses):              - **summary_type** (`str`) -- The method to use to make this summa...

[View in documentation](modeling_xlnet.py_docs.md)

### `summary_use_proj`

Occurrences: 3

Context: ...ed now, use multi-head attention              - **summary_use_proj** (`bool`) -- Add a projection after the vector e...

[View in documentation](modeling_xlnet.py_docs.md)

### `target_mapping`

Occurrences: 72

Context: ...   r,         seg_mat,         mems=None,         target_mapping=None,         output_attentions=False,     ):    ...

[View in documentation](modeling_xlnet.py_docs.md)

### `token_type_ids`

Occurrences: 30

Context: ...t_mapping: Optional[torch.Tensor] = None,         token_type_ids: Optional[torch.Tensor] = None,         input_mas...

[View in documentation](modeling_xlnet.py_docs.md)

### `torch`

Occurrences: 309

Context: ...aclass from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_xlnet.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_xlnet.py_docs.md)

### `total_loss`

Occurrences: 9

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_xlnet.py_docs.md)

### `transformer_outputs`

Occurrences: 29

Context: ...ot None else self.config.use_return_dict          transformer_outputs = self.transformer(             input_ids,       ...

[View in documentation](modeling_xlnet.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...output_x)         return output_x   # Copied from transformers.models.xlm.modeling_xlm.XLMPoolerStartLogits with...

[View in documentation](modeling_xlnet.py_docs.md)

### `transformers.models.xlm.modeling_xlm.XLMPoolerAnswerClass`

Occurrences: 1

Context: ...- 1e30 * p_mask          return x   # Copied from transformers.models.xlm.modeling_xlm.XLMPoolerAnswerClass with XLM->XLNet class XLNetPoolerAnswerClass(nn.M...

[View in documentation](modeling_xlnet.py_docs.md)

### `transformers.models.xlm.modeling_xlm.XLMPoolerEndLogits`

Occurrences: 1

Context: ...- 1e30 * p_mask          return x   # Copied from transformers.models.xlm.modeling_xlm.XLMPoolerEndLogits with XLM->XLNet class XLNetPoolerEndLogits(nn.Mod...

[View in documentation](modeling_xlnet.py_docs.md)

### `transformers.models.xlm.modeling_xlm.XLMPoolerStartLogits`

Occurrences: 1

Context: ...output_x)         return output_x   # Copied from transformers.models.xlm.modeling_xlm.XLMPoolerStartLogits with XLM->XLNet class XLNetPoolerStartLogits(nn.M...

[View in documentation](modeling_xlnet.py_docs.md)

### `transformers.models.xlm.modeling_xlm.XLMSequenceSummary`

Occurrences: 1

Context: ...(x).squeeze(-1)          return x   # Copied from transformers.models.xlm.modeling_xlm.XLMSequenceSummary with XLM->XLNet class XLNetSequenceSummary(nn.Mod...

[View in documentation](modeling_xlnet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_xlnet.py_docs.md)

### `use_cache`

Occurrences: 12

Context: ...one else self.config.use_return_dict          if "use_cache" in kwargs:             warnings.warn(           ...

[View in documentation](modeling_xlnet.py_docs.md)

### `use_mems`

Occurrences: 49

Context: ...n is None or self.mem_len == 0:             # If `use_mems` is active but no `mem_len` is defined, the model...

[View in documentation](modeling_xlnet.py_docs.md)

### `use_mems_eval`

Occurrences: 1

Context: ...use_mems if use_mems is not None else self.config.use_mems_eval          # the original code for XLNet uses shape...

[View in documentation](modeling_xlnet.py_docs.md)

### `use_mems_train`

Occurrences: 1

Context: ...use_mems if use_mems is not None else self.config.use_mems_train         else:             use_mems = use_mems if ...

[View in documentation](modeling_xlnet.py_docs.md)

### `use_return_dict`

Occurrences: 7

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if "use_cache" in kwargs:             wa...

[View in documentation](modeling_xlnet.py_docs.md)

### `v_head_h`

Occurrences: 8

Context: ...  self,         q_head,         k_head_h,         v_head_h,         k_head_r,         seg_mat=None,         ...

[View in documentation](modeling_xlnet.py_docs.md)

### `vocab_size`

Occurrences: 7

Context: ...ensor` of shape `(batch_size, num_predict, config.vocab_size)`):         Prediction scores of the language mod...

[View in documentation](modeling_xlnet.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...the License. """ PyTorch XLNet model. """  import warnings from collections.abc import Callable from datacla...

[View in documentation](modeling_xlnet.py_docs.md)

### `word_emb_k`

Occurrences: 4

Context: ...        if inputs_embeds is not None:             word_emb_k = inputs_embeds         else:             word_em...

[View in documentation](modeling_xlnet.py_docs.md)

### `word_emb_q`

Occurrences: 3

Context: ...       if target_mapping is not None:             word_emb_q = self.mask_emb.expand(target_mapping.shape[0], b...

[View in documentation](modeling_xlnet.py_docs.md)

### `word_embedding`

Occurrences: 5

Context: ...      self.n_layer = config.n_layer          self.word_embedding = nn.Embedding(config.vocab_size, config.d_model)...

[View in documentation](modeling_xlnet.py_docs.md)

### `x_size`

Occurrences: 18

Context: ... to form the relative attention score."""         x_size = x.shape          x = x.reshape(x_size[1], x_siz...

[View in documentation](modeling_xlnet.py_docs.md)

