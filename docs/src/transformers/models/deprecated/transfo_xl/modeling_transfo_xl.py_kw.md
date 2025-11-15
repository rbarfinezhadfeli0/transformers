# Keywords: modeling_transfo_xl.py

**File**: `src/transformers/models/deprecated/transfo_xl/modeling_transfo_xl.py`
**Keywords extracted**: 231

---

## Keyword Index

### `AdaptiveEmbedding`

Occurrences: 5

Context: ... attn_outputs[1:]          return outputs   class AdaptiveEmbedding(nn.Module):     def __init__(self, n_token, d_emb...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `AutoTokenizer`

Occurrences: 1

Context: ...ary.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from .... import init...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `CoreNet`

Occurrences: 3

Context: ...nner         self.dropout = dropout          self.CoreNet = nn.Sequential(             nn.Linear(d_model, d...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from .... import initialization as init...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `DeprecationWarning`

Occurrences: 1

Context: ...n"                 " attribute.",                 DeprecationWarning,             )          assert self.sample_softma...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `FloatTensor`

Occurrences: 50

Context: ...ed             self.r_r_bias = nn.Parameter(torch.FloatTensor(self.n_head, self.d_head))             self.r_w_b...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...in and Carnegie Mellon University Authors and the HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...dropout),         )          self.layer_norm = nn.LayerNorm(d_model, eps=layer_norm_epsilon)          self.pr...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `LongTensor`

Occurrences: 8

Context: ...STRING = r"""     Args:         input_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `ModelOutput`

Occurrences: 5

Context: ...mport PreTrainedModel from ....utils import (     ModelOutput,     add_code_sample_docstrings,     add_start_do...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ... [0] + self.cutoffs          self.emb_layers = nn.ModuleList()         self.emb_projs = nn.ParameterList()    ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `NotImplementedError`

Occurrences: 3

Context: ...d in our pretrained checkpoints             raise NotImplementedError  # Removed them to avoid maintaining dead code   ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `Optional`

Occurrences: 37

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `ParameterList`

Occurrences: 1

Context: ...ers = nn.ModuleList()         self.emb_projs = nn.ParameterList()         if div_val == 1:             self.emb_l...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `PositionalEmbedding`

Occurrences: 2

Context: ...t103" _CONFIG_FOR_DOC = "TransfoXLConfig"   class PositionalEmbedding(nn.Module):     def __init__(self, demb):        ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `PositionwiseFF`

Occurrences: 2

Context: ...e:             return pos_emb[:, None, :]   class PositionwiseFF(nn.Module):     def __init__(self, d_model, d_inn...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `PreTrainedModel`

Occurrences: 6

Context: ...ialization as init from ....modeling_utils import PreTrainedModel from ....utils import (     ModelOutput,     add_...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `ProjectedAdaptiveLogSoftmax`

Occurrences: 3

Context: ...Config from .modeling_transfo_xl_utilities import ProjectedAdaptiveLogSoftmax   logger = logging.get_logger(__name__)  _CHECKPO...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...missions and # limitations under the License. """ PyTorch Transformer XL model. Adapted from https://github...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `RelPartialLearnableDecoderLayer`

Occurrences: 2

Context: ...append(attn_prob)          return outputs   class RelPartialLearnableDecoderLayer(nn.Module):     def __init__(self, n_head, d_mode...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `RelPartialLearnableMultiHeadAttn`

Occurrences: 2

Context: ...rm(inp + core_out)          return output   class RelPartialLearnableMultiHeadAttn(nn.Module):     def __init__(         self,      ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `SoftMax`

Occurrences: 2

Context: ...egression if config.num_labels==1) scores (before SoftMax).         mems (`list[torch.FloatTensor]` of leng...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `TransfoXLConfig`

Occurrences: 4

Context: ... logging, ) from .configuration_transfo_xl import TransfoXLConfig from .modeling_transfo_xl_utilities import Projec...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `TransfoXLForSequenceClassification`

Occurrences: 3

Context: ...classification head on top (linear layer).      [`TransfoXLForSequenceClassification`] uses the last token in order to do the classifi...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `TransfoXLLMHeadModel`

Occurrences: 2

Context: ...     """,     TRANSFO_XL_START_DOCSTRING, ) class TransfoXLLMHeadModel(TransfoXLPreTrainedModel):     _tied_weights_keys...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `TransfoXLModel`

Occurrences: 4

Context: ...on top.",     TRANSFO_XL_START_DOCSTRING, ) class TransfoXLModel(TransfoXLPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `TransfoXLPreTrainedModel`

Occurrences: 5

Context: ...ul_(self.emb_scale)          return embed   class TransfoXLPreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ... and inputs_embeds is not None:             raise ValueError("You cannot specify both input_ids and inputs_emb...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `__init__`

Occurrences: 16

Context: ..."   class PositionalEmbedding(nn.Module):     def __init__(self, demb):         super().__init__()          ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `_get_embedding_shapes`

Occurrences: 2

Context: ...w_num_tokens          new_embedding_shapes = self._get_embedding_shapes()         self._resize_cutoffs(new_num_tokens, ne...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `_get_new_num_tokens_layer`

Occurrences: 2

Context: ...ngs()          new_num_tokens_layer, layer = self._get_new_num_tokens_layer(new_num_tokens, layer)         assert new_num_tok...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `_init_bias`

Occurrences: 5

Context: ...rmal_(weight, 0.0, self.config.init_std)      def _init_bias(self, bias):         init.constant_(bias, 0.0)   ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `_init_weight`

Occurrences: 7

Context: ...ig     base_model_prefix = "transformer"      def _init_weight(self, weight):         if self.config.init == "un...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...bias):         init.constant_(bias, 0.0)      def _init_weights(self, m):         """Initialize the weights."""  ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `_prune_heads`

Occurrences: 1

Context: ...mem_len):         self.mem_len = mem_len      def _prune_heads(self, heads):         logger.info("Head pruning i...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `_rel_shift`

Occurrences: 2

Context: ..., self.n_head * self.d_head, bias=False)      def _rel_shift(self, x):         zero_pad_shape = (x.size(0), 1)...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `_reorder_cache`

Occurrences: 1

Context: ...token = new_num_tokens      @staticmethod     def _reorder_cache(mems: list[torch.Tensor], beam_idx: torch.Tensor)...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `_resize_cutoffs`

Occurrences: 4

Context: ...hapes = self._get_embedding_shapes()         self._resize_cutoffs(new_num_tokens, new_num_tokens_layer, new_embeddi...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `_resize_token_embeddings`

Occurrences: 2

Context: ...t be 0 or less"         model_embeds = base_model._resize_token_embeddings(new_num_tokens_layer, layer)          # Update ba...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `_update_mems`

Occurrences: 2

Context: ...ms         else:             return None      def _update_mems(self, hids, mems, mlen, qlen):         # does not...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `add_code_sample_docstrings`

Occurrences: 4

Context: ...odel from ....utils import (     ModelOutput,     add_code_sample_docstrings,     add_start_docstrings,     add_start_docstrin...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `add_start_docstrings`

Occurrences: 4

Context: ... ModelOutput,     add_code_sample_docstrings,     add_start_docstrings,     add_start_docstrings_to_model_forward,     l...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `add_start_docstrings_to_model_forward`

Occurrences: 4

Context: ..._sample_docstrings,     add_start_docstrings,     add_start_docstrings_to_model_forward,     logging, ) from .configuration_transfo_xl im...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `all_ones`

Occurrences: 3

Context: ...n + qlen         if self.same_length:             all_ones = word_emb.new_ones((qlen, klen), dtype=torch.boo...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `attn_mask`

Occurrences: 10

Context: ...x)          return x      def forward(self, w, r, attn_mask=None, mems=None, output_attentions=False):       ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `attn_out`

Occurrences: 5

Context: ...self.d_head)          # linear projection         attn_out = self.o_net(attn_vec)         attn_out = self.dr...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `attn_outputs`

Occurrences: 3

Context: ...one, mems=None, output_attentions=False):         attn_outputs = self.dec_attn(             dec_inp,            ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `attn_prob`

Occurrences: 5

Context: ...)          # [qlen x klen x bsz x n_head]         attn_prob = nn.functional.softmax(attn_score, dim=1)       ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `attn_score`

Occurrences: 10

Context: ...)          # [qlen x klen x bsz x n_head]         attn_score = AC + BD         attn_score.mul_(self.scale)    ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `attn_type`

Occurrences: 5

Context: ...       self.mem_len = config.mem_len         self.attn_type = config.attn_type          if not config.untie_r...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `attn_vec`

Occurrences: 6

Context: ...prob)          # compute attention vector         attn_vec = torch.einsum("ijbn,jbnd->ibnd", (attn_prob, w_h...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `backward_compatible`

Occurrences: 1

Context: ...:         self.word_emb = new_embeddings      def backward_compatible(self):         self.sample_softmax = -1      def ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `base_model`

Occurrences: 4

Context: ...mbeddings Module of the model         """         base_model = getattr(self, self.base_model_prefix, self)  # ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ... models.     """      config: TransfoXLConfig     base_model_prefix = "transformer"      def _init_weight(self, weigh...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `batch_size`

Occurrences: 18

Context: ...last_hidden_state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):             Seq...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `beam_idx`

Occurrences: 3

Context: ...     def _reorder_cache(mems: list[torch.Tensor], beam_idx: torch.Tensor) -> list[torch.Tensor]:         """...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `beam_sample`

Occurrences: 1

Context: ...Model.beam_search`] or         [`~PreTrainedModel.beam_sample`] is called. This is required to match `mems` wit...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `beam_search`

Occurrences: 1

Context: ...o re-order the `mems` cache if [`~PreTrainedModel.beam_search`] or         [`~PreTrainedModel.beam_sample`] is ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `beg_idx`

Occurrences: 2

Context: ...        end_idx = mlen + max(0, qlen)             beg_idx = max(0, end_idx - self.mem_len)             for ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `being`

Occurrences: 2

Context: ...ls is not None:             # Prevents all labels being -100 and throwing an error             # when bac...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `clamp_len`

Occurrences: 4

Context: ...elf.same_length = config.same_length         self.clamp_len = config.clamp_len          if self.attn_type == ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `class`

Occurrences: 18

Context: ...o-xl-wt103" _CONFIG_FOR_DOC = "TransfoXLConfig"   class PositionalEmbedding(nn.Module):     def __init__(...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `cluster_bias`

Occurrences: 3

Context: ...ight(m.cluster_weight)             if hasattr(m, "cluster_bias") and m.cluster_bias is not None:                ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `cluster_weight`

Occurrences: 3

Context: ...iveLogSoftmax") != -1:             if hasattr(m, "cluster_weight") and m.cluster_weight is not None:              ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `config_class`

Occurrences: 3

Context: ...        output_type=TransfoXLModelOutput,         config_class=_CONFIG_FOR_DOC,     )     def forward(         s...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `configuration_transfo_xl`

Occurrences: 1

Context: ...docstrings_to_model_forward,     logging, ) from .configuration_transfo_xl import TransfoXLConfig from .modeling_transfo_xl_...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `core_out`

Occurrences: 15

Context: ...alization + positionwise feed-forward             core_out = self.CoreNet(self.layer_norm(inp))             ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `cutoff_ends`

Occurrences: 7

Context: ...       self.emb_scale = d_proj**0.5          self.cutoff_ends = [0] + self.cutoffs          self.emb_layers = n...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `d_emb_i`

Occurrences: 3

Context: ..._ends[i], self.cutoff_ends[i + 1]                 d_emb_i = d_embed // (div_val**i)                 self.em...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `d_embed`

Occurrences: 14

Context: ...dding(nn.Module):     def __init__(self, n_token, d_embed, d_proj, cutoffs, div_val=1, sample_softmax=False...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `d_head`

Occurrences: 27

Context: ...   self,         n_head,         d_model,         d_head,         dropout,         dropatt=0,         pre_...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `d_inner`

Occurrences: 8

Context: ...iseFF(nn.Module):     def __init__(self, d_model, d_inner, dropout, pre_lnorm=False, layer_norm_epsilon=1e-...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `d_model`

Occurrences: 24

Context: ...PositionwiseFF(nn.Module):     def __init__(self, d_model, d_inner, dropout, pre_lnorm=False, layer_norm_ep...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `d_proj`

Occurrences: 10

Context: ...Module):     def __init__(self, n_token, d_embed, d_proj, cutoffs, div_val=1, sample_softmax=False):      ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...r.py """  import warnings from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...orch/mem_transformer.py """  import warnings from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `dec_attn`

Occurrences: 2

Context: ...kwargs):         super().__init__()          self.dec_attn = RelPartialLearnableMultiHeadAttn(             n...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `dec_attn_mask`

Occurrences: 6

Context: ...ilon         )      def forward(self, dec_inp, r, dec_attn_mask=None, mems=None, output_attentions=False):       ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `dec_inp`

Occurrences: 2

Context: ...yer_norm_epsilon         )      def forward(self, dec_inp, r, dec_attn_mask=None, mems=None, output_attenti...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `div_val`

Occurrences: 12

Context: ...__init__(self, n_token, d_embed, d_proj, cutoffs, div_val=1, sample_softmax=False):         super().__init_...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `documentation`

Occurrences: 2

Context: ...ts from [`PreTrainedModel`]. Check the superclass documentation for the generic methods the     library implement...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `emb_flat`

Occurrences: 3

Context: ...)             inp_flat = inp.view(-1)             emb_flat = torch.zeros([inp_flat.size(0), self.d_proj], dt...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `emb_i`

Occurrences: 4

Context: ...ndex_select(0, indices_i) - l_idx                 emb_i = self.emb_layers[i](inp_i)                 emb_i...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `emb_layers`

Occurrences: 12

Context: ...lf.cutoff_ends = [0] + self.cutoffs          self.emb_layers = nn.ModuleList()         self.emb_projs = nn.Par...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `emb_projs`

Occurrences: 11

Context: ...   self.emb_layers = nn.ModuleList()         self.emb_projs = nn.ParameterList()         if div_val == 1:    ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `emb_scale`

Occurrences: 2

Context: ...iv_val         self.d_proj = d_proj          self.emb_scale = d_proj**0.5          self.cutoff_ends = [0] + s...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `embed_shape`

Occurrences: 2

Context: ...lat.index_copy_(0, indices_i, emb_i)              embed_shape = inp.size() + (self.d_proj,)             embed =...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `end_idx`

Occurrences: 3

Context: ....no_grad():             new_mems = []             end_idx = mlen + max(0, qlen)             beg_idx = max(0...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `eos_token_id`

Occurrences: 1

Context: ...ng NaN                 labels[0, 1] = self.config.eos_token_id          softmax_output = self.crit(pred_hid, lab...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `ff_output`

Occurrences: 2

Context: ...t_attentions=output_attentions,         )         ff_output = self.pos_ff(attn_outputs[0])          outputs =...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `forward`

Occurrences: 10

Context: ...lf.register_buffer("inv_freq", inv_freq)      def forward(self, pos_seq, bsz=None):         sinusoid_inp = ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `from`

Occurrences: 16

Context: ...icense. """ PyTorch Transformer XL model. Adapted from https://github.com/kimiyoung/transformer-xl. In p...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...  configuration. Check out the [`~PreTrainedModel.from_pretrained`] method to load the model weights. """  TRANSFO_...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `get_input_embeddings`

Occurrences: 7

Context: ...f new_num_tokens is None:             return self.get_input_embeddings()          new_num_tokens_layer, layer = self._ge...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt ProjectedAdaptiveLogSoftmax   logger = logging.get_logger(__name__)  _CHECKPOINT_FOR_DOC = "transfo-xl/tran...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...ransformer_outputs.attentions,         )      def get_output_embeddings(self):         """Double-check if you are using a...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `hidden_dim`

Occurrences: 2

Context: ...nd transpose to library standard shape [bsz, len, hidden_dim]             hids.append(core_out)             hi...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...atTensor` of shape `(batch_size, sequence_length, hidden_size)`):             Sequence of hidden-states at the ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `hidden_states`

Occurrences: 14

Context: ...t ids as they have already been computed.         hidden_states (`tuple(torch.FloatTensor)`, *optional*, returned...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `https`

Occurrences: 4

Context: ...e. """ PyTorch Transformer XL model. Adapted from https://github.com/kimiyoung/transformer-xl. In particu...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `incorporating`

Occurrences: 1

Context: ....view(bsz, tgt_len - 1)             # Avoids from incorporating padding (-100) tokens into loss value            ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `index_copy_`

Occurrences: 1

Context: ...b_i, self.emb_projs[i])                  emb_flat.index_copy_(0, indices_i, emb_i)              embed_shape = i...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `index_select`

Occurrences: 2

Context: ...       continue                  inp_i = inp_flat.index_select(0, indices_i) - l_idx                 emb_i = sel...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `indices_i`

Occurrences: 4

Context: ...at >= l_idx) & (inp_flat < r_idx)                 indices_i = mask_i.nonzero().squeeze()                  if ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `init_mems`

Occurrences: 4

Context: ...t implemented for Transformer-XL model")      def init_mems(self, bsz):         if self.mem_len > 0:         ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `init_range`

Occurrences: 2

Context: ...":             init.uniform_(weight, -self.config.init_range, self.config.init_range)         elif self.config...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `init_std`

Occurrences: 2

Context: ...            init.normal_(weight, 0.0, self.config.init_std)      def _init_bias(self, bias):         init.co...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...Loss, CrossEntropyLoss, MSELoss  from .... import initialization as init from ....modeling_utils import PreTrained...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `inp_flat`

Occurrences: 5

Context: ...      param = next(self.parameters())             inp_flat = inp.view(-1)             emb_flat = torch.zeros...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `inp_i`

Occurrences: 2

Context: ... 0:                     continue                  inp_i = inp_flat.index_select(0, indices_i) - l_idx    ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `input_ids`

Occurrences: 33

Context: ...NSFO_XL_INPUTS_DOCSTRING = r"""     Args:         input_ids (`torch.LongTensor` of shape `(batch_size, sequen...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `inputs_embeds`

Occurrences: 26

Context: ..._ids` as they have already been computed.         inputs_embeds (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `inv_freq`

Occurrences: 4

Context: ...r().__init__()          self.demb = demb          inv_freq = 1 / (10000 ** (torch.arange(0.0, demb, 2.0) / d...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `key_seq_len`

Occurrences: 1

Context: ...rary standard shape [bsz, n_heads, query_seq_len, key_seq_len]             attentions = tuple(t.permute(2, 3, 0...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `l_idx`

Occurrences: 5

Context: ...or i in range(len(self.cutoffs)):                 l_idx, r_idx = self.cutoff_ends[i], self.cutoff_ends[i ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `last_hidden`

Occurrences: 2

Context: ...      return_dict=return_dict,         )          last_hidden = transformer_outputs[0]         pred_hid = last_...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `last_hidden_state`

Occurrences: 3

Context: ...speed up sequential decoding).      Args:         last_hidden_state (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `layer_norm`

Occurrences: 7

Context: ...     nn.Dropout(dropout),         )          self.layer_norm = nn.LayerNorm(d_model, eps=layer_norm_epsilon)  ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 11

Context: ...self, d_model, d_inner, dropout, pre_lnorm=False, layer_norm_epsilon=1e-5):         super().__init__()          self.d...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `layer_outputs`

Occurrences: 3

Context: ...None if mems is None else mems[i]                 layer_outputs = layer(                     core_out,           ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `layer_past`

Occurrences: 3

Context: ...     generation step.         """         return [layer_past.index_select(1, beam_idx.to(layer_past.device)) f...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `logits`

Occurrences: 9

Context: ...regression if config.num_labels==1) loss.         logits (`torch.FloatTensor` of shape `(batch_size, confi...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `loss_fct`

Occurrences: 7

Context: ...fig.problem_type == "regression":                 loss_fct = MSELoss()                 if self.num_labels ==...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `mask_i`

Occurrences: 2

Context: ...ends[i], self.cutoff_ends[i + 1]                  mask_i = (inp_flat >= l_idx) & (inp_flat < r_idx)       ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `mask_len`

Occurrences: 3

Context: ..._ones((qlen, klen), dtype=torch.bool)             mask_len = klen - self.mem_len             if mask_len > 0...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `mask_shift_len`

Occurrences: 3

Context: ..._len             if mask_len > 0:                 mask_shift_len = qlen - mask_len             else:              ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `mask_value`

Occurrences: 3

Context: ...+ BD         attn_score.mul_(self.scale)          mask_value = torch.finfo(attn_score.dtype).min          # co...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `masked_fill`

Occurrences: 2

Context: ..._score = (                     attn_score.float().masked_fill(attn_mask[None, :, :, None], mask_value).type_as(...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `mem_len`

Occurrences: 11

Context: ...       self.n_layer = config.n_layer         self.mem_len = config.mem_len         self.attn_type = config....

[View in documentation](modeling_transfo_xl.py_docs.md)

### `mem_transformer`

Occurrences: 1

Context: ....com/kimiyoung/transformer-xl/blob/master/pytorch/mem_transformer.py """  import warnings from dataclasses import d...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `mems_i`

Occurrences: 2

Context: ...            hids.append(core_out)                 mems_i = None if mems is None else mems[i]              ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `miss_valid_label`

Occurrences: 2

Context: ...          # when backwarding the loss             miss_valid_label = labels[0, 1:].sum() == (labels.size(1) - 1) * -...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `model_embeds`

Occurrences: 2

Context: ... new embedding layer cannot be 0 or less"         model_embeds = base_model._resize_token_embeddings(new_num_tok...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `model_kwargs`

Occurrences: 1

Context: ...neration(self, input_ids, past_key_values=None, **model_kwargs):         inputs = {}          # if past is defin...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `modeling_transfo_xl_utilities`

Occurrences: 2

Context: ...iguration_transfo_xl import TransfoXLConfig from .modeling_transfo_xl_utilities import ProjectedAdaptiveLogSoftmax   logger = log...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ... from .... import initialization as init from ....modeling_utils import PreTrainedModel from ....utils import (   ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `n_head`

Occurrences: 30

Context: ....Module):     def __init__(         self,         n_head,         d_model,         d_head,         dropout...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `n_heads`

Occurrences: 1

Context: ...      # Transpose to library standard shape [bsz, n_heads, query_seq_len, key_seq_len]             attentio...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `n_layer`

Occurrences: 4

Context: ...f.drop = nn.Dropout(config.dropout)          self.n_layer = config.n_layer         self.mem_len = config.me...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `n_layers`

Occurrences: 4

Context: ...mems (`list[torch.FloatTensor]` of length `config.n_layers`):             Contains pre-computed hidden-state...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `n_token`

Occurrences: 9

Context: ...ptiveEmbedding(nn.Module):     def __init__(self, n_token, d_embed, d_proj, cutoffs, div_val=1, sample_soft...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `new_cutoffs`

Occurrences: 3

Context: ...w_emb_size, new_embedding_shapes, layer):         new_cutoffs = super()._resize_cutoffs(new_num_tokens, new_emb...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `new_emb_size`

Occurrences: 3

Context: ...()      def _resize_cutoffs(self, new_num_tokens, new_emb_size, new_embedding_shapes, layer):         embeddings...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `new_embedding_shapes`

Occurrences: 6

Context: ...     base_model.n_token = new_num_tokens          new_embedding_shapes = self._get_embedding_shapes()         self._resi...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `new_embeddings`

Occurrences: 2

Context: ...self.word_emb      def set_input_embeddings(self, new_embeddings):         self.word_emb = new_embeddings      def...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `new_embeddings_layer`

Occurrences: 2

Context: ...ns is None:             return embeddings         new_embeddings_layer = self._get_resized_embeddings(embeddings.emb_lay...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `new_mems`

Occurrences: 6

Context: ...to mems         with torch.no_grad():             new_mems = []             end_idx = mlen + max(0, qlen)   ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `new_num_tokens`

Occurrences: 19

Context: ...(m.r_bias)      def resize_token_embeddings(self, new_num_tokens: Optional[int] = None, layer: Optional[int] = -1)...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `new_num_tokens_layer`

Occurrences: 6

Context: ...      return self.get_input_embeddings()          new_num_tokens_layer, layer = self._get_new_num_tokens_layer(new_num_t...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `new_ones`

Occurrences: 2

Context: ...self.same_length:             all_ones = word_emb.new_ones((qlen, klen), dtype=torch.bool)             mask_...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...s that can be cached into mems         with torch.no_grad():             new_mems = []             end_idx ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `num_heads`

Occurrences: 3

Context: ...nsor` (one for each layer) of shape `(batch_size, num_heads, sequence_length,             sequence_length)`. ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `num_labels`

Occurrences: 13

Context: ...          Classification (or regression if config.num_labels==1) loss.         logits (`torch.FloatTensor` of ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `o_net`

Occurrences: 2

Context: ...  self.dropatt = nn.Dropout(dropatt)         self.o_net = nn.Linear(n_head * d_head, d_model, bias=False)...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `out_layer`

Occurrences: 1

Context: ... self.sample_softmax > 0:             return self.out_layer         else:             return self.crit.out_la...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `out_layers`

Occurrences: 2

Context: ..._weights_keys = {r"crit\.out_projs\.\d+": r"crit\.out_layers\.\d+\.weight"}      def __init__(self, config):  ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `out_projs`

Occurrences: 7

Context: ...t_bias(m.cluster_bias)             if hasattr(m, "out_projs"):                 for i in range(len(m.out_projs...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `output_attentions`

Occurrences: 28

Context: ...ef forward(self, w, r, attn_mask=None, mems=None, output_attentions=False):         qlen, rlen, bsz = w.size(0), r.si...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `output_hidden_states`

Occurrences: 19

Context: ...e(torch.FloatTensor)`, *optional*, returned when `output_hidden_states=True` is passed or when `config.output_hidden_sta...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `output_type`

Occurrences: 3

Context: ...(         checkpoint=_CHECKPOINT_FOR_DOC,         output_type=TransfoXLModelOutput,         config_class=_CONFI...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `pad_token_id`

Occurrences: 5

Context: ...to know the position of the last token. If a     `pad_token_id` is defined in the configuration, it finds the la...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `past_key_values`

Occurrences: 3

Context: ...ef prepare_inputs_for_generation(self, input_ids, past_key_values=None, **model_kwargs):         inputs = {}       ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `pooled_logits`

Occurrences: 7

Context: ...with `inputs_embeds.`"                 )          pooled_logits = logits[range(batch_size), sequence_lengths]    ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `pos_emb`

Occurrences: 9

Context: ...inp = torch.outer(pos_seq, self.inv_freq)         pos_emb = torch.cat([sinusoid_inp.sin(), sinusoid_inp.cos...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `pos_ff`

Occurrences: 2

Context: ...yer_norm_epsilon, **kwargs         )         self.pos_ff = PositionwiseFF(             d_model, d_inner, d...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `pos_seq`

Occurrences: 5

Context: ...ffer("inv_freq", inv_freq)      def forward(self, pos_seq, bsz=None):         sinusoid_inp = torch.outer(po...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `post_init`

Occurrences: 3

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `pre_lnorm`

Occurrences: 14

Context: ...    def __init__(self, d_model, d_inner, dropout, pre_lnorm=False, layer_norm_epsilon=1e-5):         super()....

[View in documentation](modeling_transfo_xl.py_docs.md)

### `pred_hid`

Occurrences: 2

Context: ...     last_hidden = transformer_outputs[0]         pred_hid = last_hidden[:, -tgt_len:]          if labels is...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `prediction_scores`

Occurrences: 10

Context: ...  Language modeling losses (not reduced).         prediction_scores (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...         return self.crit.out_layers[-1]      def prepare_inputs_for_generation(self, input_ids, past_key_values=None, **model_kw...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `proj_init_std`

Occurrences: 2

Context: ...    init.normal_(m.emb_projs[i], 0.0, self.config.proj_init_std)         elif classname.find("Embedding") != -1: ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `qkv_net`

Occurrences: 5

Context: ...head         self.dropout = dropout          self.qkv_net = nn.Linear(d_model, 3 * n_head * d_head, bias=Fa...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `query_seq_len`

Occurrences: 1

Context: ...ranspose to library standard shape [bsz, n_heads, query_seq_len, key_seq_len]             attentions = tuple(t.pe...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `r_bias`

Occurrences: 2

Context: ...nit_weight(m.r_r_bias)             if hasattr(m, "r_bias"):                 self._init_bias(m.r_bias)     ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `r_emb`

Occurrences: 2

Context: ...(m.bias)         else:             if hasattr(m, "r_emb"):                 self._init_weight(m.r_emb)    ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `r_head_k`

Occurrences: 5

Context: ...          w_heads = self.qkv_net(cat)             r_head_k = self.r_net(r)              w_head_q, w_head_k, ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `r_idx`

Occurrences: 4

Context: ... range(len(self.cutoffs)):                 l_idx, r_idx = self.cutoff_ends[i], self.cutoff_ends[i + 1]   ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `r_net`

Occurrences: 3

Context: ...           self.r_w_bias = r_w_bias          self.r_net = nn.Linear(self.d_model, self.n_head * self.d_he...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `r_r_bias`

Occurrences: 11

Context: ...      dropatt=0,         pre_lnorm=False,         r_r_bias=None,         r_w_bias=None,         layer_norm_e...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `r_w_bias`

Occurrences: 11

Context: ...  pre_lnorm=False,         r_r_bias=None,         r_w_bias=None,         layer_norm_epsilon=1e-5,     ):    ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...orch.arange(0.0, demb, 2.0) / demb))         self.register_buffer("inv_freq", inv_freq)      def forward(self, pos_...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `reset_memory_length`

Occurrences: 3

Context: ...(self):         self.sample_softmax = -1      def reset_memory_length(self, mem_len):         self.mem_len = mem_len   ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...               self._init_bias(m.r_bias)      def resize_token_embeddings(self, new_num_tokens: Optional[int] = None, layer...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `return_dict`

Occurrences: 20

Context: ...rned tensors for             more detail.         return_dict (`bool`, *optional*):             Whether or not ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `rr_head_q`

Occurrences: 2

Context: ...w_head_k))  # qlen x klen x bsz x n_head          rr_head_q = w_head_q + self.r_r_bias         BD = torch.ein...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `rw_head_q`

Occurrences: 2

Context: ...d_head          # compute attention score         rw_head_q = w_head_q + self.r_w_bias  # qlen x bsz x n_head...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `same_length`

Occurrences: 3

Context: ...them to avoid maintaining dead code          self.same_length = config.same_length         self.clamp_len = con...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `sample_softmax`

Occurrences: 7

Context: ...lf, n_token, d_embed, d_proj, cutoffs, div_val=1, sample_softmax=False):         super().__init__()          self....

[View in documentation](modeling_transfo_xl.py_docs.md)

### `sequence_length`

Occurrences: 17

Context: ...state (`torch.FloatTensor` of shape `(batch_size, sequence_length, hidden_size)`):             Sequence of hidden-s...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `sequence_lengths`

Occurrences: 8

Context: ... if self.config.pad_token_id is None:             sequence_lengths = -1         else:             if input_ids is no...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ...ayers[layer] = new_embeddings_layer          self.set_input_embeddings(embeddings)          return self.get_input_embedd...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `shape`

Occurrences: 29

Context: ...      new_num_tokens             - sum(emb.weight.shape[0] for emb in embeddings.emb_layers[:layer])     ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `sinusoid_inp`

Occurrences: 3

Context: ...    def forward(self, pos_seq, bsz=None):         sinusoid_inp = torch.outer(pos_seq, self.inv_freq)         pos...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `softmax_output`

Occurrences: 3

Context: ... labels[0, 1] = self.config.eos_token_id          softmax_output = self.crit(pred_hid, labels)         prediction_...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `tgt_len`

Occurrences: 5

Context: ...       if input_ids is not None:             bsz, tgt_len = input_ids.size(0), input_ids.size(1)         el...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `tie_proj`

Occurrences: 3

Context: ...     if self.config.tie_projs:             for i, tie_proj in enumerate(self.config.tie_projs):             ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `tie_projs`

Occurrences: 2

Context: ...ghts are tied         """          if self.config.tie_projs:             for i, tie_proj in enumerate(self.co...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `tie_weights`

Occurrences: 3

Context: ...s embeddings afterwards if the model class has a *tie_weights()* method.          Arguments:             new_nu...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `torch`

Occurrences: 95

Context: ...aclass from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `torch.nn`

Occurrences: 5

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `trainer_compatible`

Occurrences: 5

Context: ...mple_softmax = config.sample_softmax         self.trainer_compatible = getattr(config, "trainer_compatible", False)   ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `transformer_outputs`

Occurrences: 13

Context: ...cify either input_ids or inputs_embeds")          transformer_outputs = self.transformer(             input_ids,       ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `type_as`

Occurrences: 3

Context: ...ked_fill(attn_mask[None, :, :, None], mask_value).type_as(attn_score)                 )             elif at...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t warnings from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `untie_r`

Occurrences: 3

Context: ...tn_type = config.attn_type          if not config.untie_r:             self.r_w_bias = nn.Parameter(torch.F...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # the original code for Transformer-XL u...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `view_as`

Occurrences: 1

Context: ...d.view(*x_padded_shape)          x = x_padded[1:].view_as(x)          return x      def forward(self, w, r,...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `vocab_size`

Occurrences: 9

Context: ...s matrix of the model if new_num_tokens != config.vocab_size. Take care of tying         weights embeddings af...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `w_head_k`

Occurrences: 6

Context: ...  r_head_k = self.r_net(r)              w_head_q, w_head_k, w_head_v = torch.chunk(w_heads, 3, dim=-1)      ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `w_head_q`

Occurrences: 8

Context: ...            r_head_k = self.r_net(r)              w_head_q, w_head_k, w_head_v = torch.chunk(w_heads, 3, dim...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `w_head_v`

Occurrences: 5

Context: ... = self.r_net(r)              w_head_q, w_head_k, w_head_v = torch.chunk(w_heads, 3, dim=-1)             w_h...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `w_heads`

Occurrences: 6

Context: ...0)             if self.pre_lnorm:                 w_heads = self.qkv_net(self.layer_norm(cat))             ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...     sequence_lengths = -1                 logger.warning_once(                     f"{self.__class__.__name__} ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...lob/master/pytorch/mem_transformer.py """  import warnings from dataclasses import dataclass from typing imp...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `with`

Occurrences: 11

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `word_emb`

Occurrences: 13

Context: ...        self.d_head = config.d_head          self.word_emb = AdaptiveEmbedding(             config.vocab_siz...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `x_padded`

Occurrences: 4

Context: ...ad_shape, device=x.device, dtype=x.dtype)         x_padded = torch.cat([zero_pad, x], dim=1)          x_padd...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `x_padded_shape`

Occurrences: 2

Context: ...padded = torch.cat([zero_pad, x], dim=1)          x_padded_shape = (x.size(1) + 1, x.size(0)) + x.size()[2:]      ...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `zero_pad`

Occurrences: 2

Context: ...pad_shape = (x.size(0), 1) + x.size()[2:]         zero_pad = torch.zeros(zero_pad_shape, device=x.device, dt...

[View in documentation](modeling_transfo_xl.py_docs.md)

### `zero_pad_shape`

Occurrences: 2

Context: ...bias=False)      def _rel_shift(self, x):         zero_pad_shape = (x.size(0), 1) + x.size()[2:]         zero_pad ...

[View in documentation](modeling_transfo_xl.py_docs.md)

