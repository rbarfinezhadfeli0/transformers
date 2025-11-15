# Keywords: modeling_flaubert.py

**File**: `src/transformers/models/flaubert/modeling_flaubert.py`
**Keywords extracted**: 268

---

## Keyword Index

### `AdaptiveLogSoftmaxWithLoss`

Occurrences: 1

Context: ...as=True)         else:             self.proj = nn.AdaptiveLogSoftmaxWithLoss(                 in_features=dim,                ...

[View in documentation](modeling_flaubert.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...   ```python         >>> from transformers import AutoTokenizer, FlaubertForQuestionAnswering         >>> import ...

[View in documentation](modeling_flaubert.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 3

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_flaubert.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...rationMixin from ...modeling_outputs import (     BaseModelOutput,     MaskedLMOutput,     MultipleChoiceModelOutpu...

[View in documentation](modeling_flaubert.py_docs.md)

### `Callable`

Occurrences: 2

Context: ... XLM."""  import math from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_flaubert.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 6

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_flaubert.py_docs.md)

### `DynamicCache`

Occurrences: 3

Context: ...t gelu, get_activation from ...cache_utils import DynamicCache, EncoderDecoderCache from ...generation import Ge...

[View in documentation](modeling_flaubert.py_docs.md)

### `EncoderDecoderCache`

Occurrences: 8

Context: ...tivation from ...cache_utils import DynamicCache, EncoderDecoderCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_flaubert.py_docs.md)

### `FlaubertConfig`

Occurrences: 12

Context: ...ring, logging from .configuration_flaubert import FlaubertConfig   logger = logging.get_logger(__name__)   # Copie...

[View in documentation](modeling_flaubert.py_docs.md)

### `FlaubertForMultipleChoice`

Occurrences: 2

Context: ...h XLM_INPUTS->FLAUBERT_INPUTS,XLM->Flaubert class FlaubertForMultipleChoice(FlaubertPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_flaubert.py_docs.md)

### `FlaubertForQuestionAnswering`

Occurrences: 4

Context: ...h XLM_INPUTS->FLAUBERT_INPUTS,XLM->Flaubert class FlaubertForQuestionAnswering(FlaubertPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_flaubert.py_docs.md)

### `FlaubertForQuestionAnsweringOutput`

Occurrences: 3

Context: ...rQuestionAnsweringOutput with XLM->Flaubert class FlaubertForQuestionAnsweringOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_flaubert.py_docs.md)

### `FlaubertForQuestionAnsweringSimple`

Occurrences: 2

Context: ...h XLM_INPUTS->FLAUBERT_INPUTS,XLM->Flaubert class FlaubertForQuestionAnsweringSimple(FlaubertPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_flaubert.py_docs.md)

### `FlaubertForSequenceClassification`

Occurrences: 2

Context: ...h XLM_INPUTS->FLAUBERT_INPUTS,XLM->Flaubert class FlaubertForSequenceClassification(FlaubertPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_flaubert.py_docs.md)

### `FlaubertForTokenClassification`

Occurrences: 2

Context: ...h XLM_INPUTS->FLAUBERT_INPUTS,XLM->Flaubert class FlaubertForTokenClassification(FlaubertPreTrainedModel):     def __init__(self, ...

[View in documentation](modeling_flaubert.py_docs.md)

### `FlaubertModel`

Occurrences: 9

Context: ...nes_(module.weight)         if isinstance(module, FlaubertModel) and self.config.sinusoidal_embeddings:          ...

[View in documentation](modeling_flaubert.py_docs.md)

### `FlaubertPoolerAnswerClass`

Occurrences: 2

Context: ...xlm.XLMPoolerAnswerClass with XLM->Flaubert class FlaubertPoolerAnswerClass(nn.Module):     """     Compute SQuAD 2.0 answer ...

[View in documentation](modeling_flaubert.py_docs.md)

### `FlaubertPoolerEndLogits`

Occurrences: 2

Context: ...g_xlm.XLMPoolerEndLogits with XLM->Flaubert class FlaubertPoolerEndLogits(nn.Module):     """     Compute SQuAD end logits ...

[View in documentation](modeling_flaubert.py_docs.md)

### `FlaubertPoolerStartLogits`

Occurrences: 2

Context: ...xlm.XLMPoolerStartLogits with XLM->Flaubert class FlaubertPoolerStartLogits(nn.Module):     """     Compute SQuAD start logit...

[View in documentation](modeling_flaubert.py_docs.md)

### `FlaubertPreTrainedModel`

Occurrences: 9

Context: ...g_xlm.XLMPreTrainedModel with XLM->Flaubert class FlaubertPreTrainedModel(PreTrainedModel):     config: FlaubertConfig     ...

[View in documentation](modeling_flaubert.py_docs.md)

### `FlaubertPredLayer`

Occurrences: 2

Context: ...odeling_xlm.XLMPredLayer with XLM->Flaubert class FlaubertPredLayer(nn.Module):     """     Prediction layer (cross_e...

[View in documentation](modeling_flaubert.py_docs.md)

### `FlaubertSQuADHead`

Occurrences: 3

Context: ...estion answering models using a [`~modeling_utils.FlaubertSQuADHead`].     """ ) # Copied from transformers.models.xl...

[View in documentation](modeling_flaubert.py_docs.md)

### `FlaubertSequenceSummary`

Occurrences: 3

Context: ...g_xlm.XLMSequenceSummary with XLM->Flaubert class FlaubertSequenceSummary(nn.Module):     r"""     Compute a single vector ...

[View in documentation](modeling_flaubert.py_docs.md)

### `FlaubertSquadHeadOutput`

Occurrences: 4

Context: ...g_xlm.XLMSquadHeadOutput with XLM->Flaubert class FlaubertSquadHeadOutput(ModelOutput):     r"""     loss (`torch.FloatTens...

[View in documentation](modeling_flaubert.py_docs.md)

### `FlaubertWithLMHeadModel`

Occurrences: 2

Context: ...ied to the input     embeddings).     """ ) class FlaubertWithLMHeadModel(FlaubertPreTrainedModel, GenerationMixin):     _t...

[View in documentation](modeling_flaubert.py_docs.md)

### `FloatTensor`

Occurrences: 63

Context: ...ut.requires_grad = False     out[:, 0::2] = torch.FloatTensor(np.sin(position_enc[:, 0::2]))     out[:, 1::2] =...

[View in documentation](modeling_flaubert.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...he, EncoderDecoderCache from ...generation import GenerationMixin from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_flaubert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...opyright 2019-present CNRS, Facebook Inc. and the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_flaubert.py_docs.md)

### `LayerDrop`

Occurrences: 1

Context: ...     for i in range(self.n_layers):             # LayerDrop             if self.training:                 dro...

[View in documentation](modeling_flaubert.py_docs.md)

### `LayerNorm`

Occurrences: 8

Context: ...         self.activation = nn.Tanh()         self.LayerNorm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_flaubert.py_docs.md)

### `LongTensor`

Occurrences: 51

Context: ...lities (beam-search).     start_top_index (`torch.LongTensor` of shape `(batch_size, config.start_n_top)`, *op...

[View in documentation](modeling_flaubert.py_docs.md)

### `ModelOutput`

Occurrences: 3

Context: ...rt apply_chunking_to_forward from ...utils import ModelOutput, auto_docstring, logging from .configuration_flau...

[View in documentation](modeling_flaubert.py_docs.md)

### `ModuleList`

Occurrences: 6

Context: ...# transformer layers         self.attentions = nn.ModuleList()         self.layer_norm1 = nn.ModuleList()     ...

[View in documentation](modeling_flaubert.py_docs.md)

### `MultiHeadAttention`

Occurrences: 4

Context: ... Copied from transformers.models.xlm.modeling_xlm.MultiHeadAttention class MultiHeadAttention(nn.Module):     def __in...

[View in documentation](modeling_flaubert.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...rt (     BaseModelOutput,     MaskedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_flaubert.py_docs.md)

### `NotImplementedError`

Occurrences: 3

Context: ...ntion module of PyTorch >=1.1.0             raise NotImplementedError          self.summary = nn.Identity()         if ...

[View in documentation](modeling_flaubert.py_docs.md)

### `Optional`

Occurrences: 121

Context: ...m dataclasses import dataclass from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_flaubert.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_fo...

[View in documentation](modeling_flaubert.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_flaubert.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...rmissions and # limitations under the License. """PyTorch Flaubert model, based on XLM."""  import math fro...

[View in documentation](modeling_flaubert.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_flaubert.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_flaubert.py_docs.md)

### `SquadHead`

Occurrences: 1

Context: ...for outputs of question answering models using a `SquadHead`.     """ ) # Copied from transformer.models.xlm....

[View in documentation](modeling_flaubert.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_flaubert.py_docs.md)

### `TransformerFFN`

Occurrences: 3

Context: ... Copied from transformers.models.xlm.modeling_xlm.TransformerFFN class TransformerFFN(nn.Module):     def __init__...

[View in documentation](modeling_flaubert.py_docs.md)

### `__init__`

Occurrences: 32

Context: ...tion class MultiHeadAttention(nn.Module):     def __init__(self, n_heads, dim, config, layer_idx: int = 0): ...

[View in documentation](modeling_flaubert.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...langs": langs_list}      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights....

[View in documentation](modeling_flaubert.py_docs.md)

### `activation_string`

Occurrences: 3

Context: ....Linear(config.hidden_size, num_classes)          activation_string = getattr(config, "summary_activation", None)    ...

[View in documentation](modeling_flaubert.py_docs.md)

### `adaptive_softmax`

Occurrences: 1

Context: ...):     """     Prediction layer (cross_entropy or adaptive_softmax).     """      def __init__(self, config):       ...

[View in documentation](modeling_flaubert.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ....tensor(tokenizer.encode("Hello, my dog is cute", add_special_tokens=True)).unsqueeze(         ...     0         ... )...

[View in documentation](modeling_flaubert.py_docs.md)

### `answer_class`

Occurrences: 3

Context: ...ts = FlaubertPoolerEndLogits(config)         self.answer_class = FlaubertPoolerAnswerClass(config)      @auto_do...

[View in documentation](modeling_flaubert.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ...port PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_flaubert.py_docs.md)

### `asm_cutoffs`

Occurrences: 1

Context: ...es=config.n_words,                 cutoffs=config.asm_cutoffs,                 div_value=config.asm_div_value, ...

[View in documentation](modeling_flaubert.py_docs.md)

### `asm_div_value`

Occurrences: 1

Context: ...fig.asm_cutoffs,                 div_value=config.asm_div_value,                 head_bias=True,  # default is Fa...

[View in documentation](modeling_flaubert.py_docs.md)

### `attention_dropout`

Occurrences: 4

Context: ...im = dim // n_heads         self.dropout = config.attention_dropout         assert self.dim % self.n_heads == 0      ...

[View in documentation](modeling_flaubert.py_docs.md)

### `attention_mask`

Occurrences: 32

Context: ...= None         return {"input_ids": inputs_list, "attention_mask": attns_list, "langs": langs_list}      @torch.no...

[View in documentation](modeling_flaubert.py_docs.md)

### `attn_mask`

Occurrences: 9

Context: ...)     bs = lengths.size(0)     if causal:         attn_mask = alen[None, None, :].repeat(bs, slen, 1) <= alen...

[View in documentation](modeling_flaubert.py_docs.md)

### `attn_outputs`

Occurrences: 6

Context: ...            if not self.pre_norm:                 attn_outputs = self.attentions[i](                     tensor,...

[View in documentation](modeling_flaubert.py_docs.md)

### `attns_list`

Occurrences: 2

Context: ...0, 1], [1, 2, 3, 0, 0], [0, 0, 0, 4, 5]])         attns_list = torch.tensor([[1, 1, 0, 0, 1], [1, 1, 1, 0, 0],...

[View in documentation](modeling_flaubert.py_docs.md)

### `auto_docstring`

Occurrences: 20

Context: ...king_to_forward from ...utils import ModelOutput, auto_docstring, logging from .configuration_flaubert import Flau...

[View in documentation](modeling_flaubert.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...(PreTrainedModel):     config: FlaubertConfig     base_model_prefix = "transformer"      def __init__(self, *inputs, ...

[View in documentation](modeling_flaubert.py_docs.md)

### `batch_size`

Occurrences: 54

Context: ...art_top_log_probs (`torch.FloatTensor` of shape `(batch_size, config.start_n_top)`, *optional*, returned if `s...

[View in documentation](modeling_flaubert.py_docs.md)

### `cache`

Occurrences: 48

Context: ...    input,         mask,         kv=None,         cache=None,         output_attentions=False,         ca...

[View in documentation](modeling_flaubert.py_docs.md)

### `cache_position`

Occurrences: 8

Context: ...he=None,         output_attentions=False,         cache_position=None,     ):         """         Self-attention (...

[View in documentation](modeling_flaubert.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: .....activations import gelu, get_activation from ...cache_utils import DynamicCache, EncoderDecoderCache from ......

[View in documentation](modeling_flaubert.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ...u_activation else nn.functional.relu         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_flaubert.py_docs.md)

### `classification`

Occurrences: 12

Context: ... token, end token (and is_impossible if provided) classification         losses.     start_top_log_probs (`torch.F...

[View in documentation](modeling_flaubert.py_docs.md)

### `cls_index`

Occurrences: 32

Context: ...tions: Optional[torch.LongTensor] = None,         cls_index: Optional[torch.LongTensor] = None,     ) -> torc...

[View in documentation](modeling_flaubert.py_docs.md)

### `cls_logits`

Occurrences: 13

Context: ...n_top` end token possibilities (beam-search).     cls_logits (`torch.FloatTensor` of shape `(batch_size,)`, *o...

[View in documentation](modeling_flaubert.py_docs.md)

### `cls_loss`

Occurrences: 2

Context: ..._fct_cls = nn.BCEWithLogitsLoss()                 cls_loss = loss_fct_cls(cls_logits, is_impossible)        ...

[View in documentation](modeling_flaubert.py_docs.md)

### `cls_token_state`

Occurrences: 3

Context: ...d(-1, -1, hsz)  # shape (bsz, 1, hsz)             cls_token_state = hidden_states.gather(-2, cls_index).squeeze(-2)...

[View in documentation](modeling_flaubert.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...laubert model, based on XLM."""  import math from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_flaubert.py_docs.md)

### `configuration_flaubert`

Occurrences: 1

Context: ...import ModelOutput, auto_docstring, logging from .configuration_flaubert import FlaubertConfig   logger = logging.get_logg...

[View in documentation](modeling_flaubert.py_docs.md)

### `create_sinusoidal_embeddings`

Occurrences: 3

Context: ... Copied from transformers.models.xlm.modeling_xlm.create_sinusoidal_embeddings def create_sinusoidal_embeddings(n_pos, dim, out)...

[View in documentation](modeling_flaubert.py_docs.md)

### `cross_attention_cache`

Occurrences: 1

Context: ...                     curr_past_key_values = cache.cross_attention_cache                 else:                     curr_pa...

[View in documentation](modeling_flaubert.py_docs.md)

### `cross_attentions`

Occurrences: 1

Context: ...not None and is_updated:             # reuse k,v, cross_attentions             k = curr_past_key_values.key_cache[se...

[View in documentation](modeling_flaubert.py_docs.md)

### `cross_entropy`

Occurrences: 2

Context: ...edLayer(nn.Module):     """     Prediction layer (cross_entropy or adaptive_softmax).     """      def __init__(s...

[View in documentation](modeling_flaubert.py_docs.md)

### `curr_past_key_values`

Occurrences: 6

Context: ...l key/value_states from cache                     curr_past_key_values = cache.cross_attention_cache                 els...

[View in documentation](modeling_flaubert.py_docs.md)

### `current_states`

Occurrences: 3

Context: ...            curr_past_key_values = cache          current_states = kv if is_cross_attention else input         if ...

[View in documentation](modeling_flaubert.py_docs.md)

### `custom_intro`

Occurrences: 6

Context: ...training)         return x   @auto_docstring(     custom_intro="""     The bare Flaubert Model transformer outpu...

[View in documentation](modeling_flaubert.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import numpy ...

[View in documentation](modeling_flaubert.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...rt math from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_flaubert.py_docs.md)

### `dim_hidden`

Occurrences: 3

Context: ...merFFN(nn.Module):     def __init__(self, in_dim, dim_hidden, out_dim, config):         super().__init__()    ...

[View in documentation](modeling_flaubert.py_docs.md)

### `div_value`

Occurrences: 1

Context: ...      cutoffs=config.asm_cutoffs,                 div_value=config.asm_div_value,                 head_bias=T...

[View in documentation](modeling_flaubert.py_docs.md)

### `dropout_probability`

Occurrences: 2

Context: ...rop             if self.training:                 dropout_probability = torch.rand([])                 if dropout_proba...

[View in documentation](modeling_flaubert.py_docs.md)

### `dummy_inputs`

Occurrences: 1

Context: ..._init__(*inputs, **kwargs)      @property     def dummy_inputs(self):         inputs_list = torch.tensor([[7, 6,...

[View in documentation](modeling_flaubert.py_docs.md)

### `effective_batch_size`

Occurrences: 2

Context: ...id         lang_id = self.config.lang_id          effective_batch_size = input_ids.shape[0]         mask_token = torch.f...

[View in documentation](modeling_flaubert.py_docs.md)

### `emb_dim`

Occurrences: 3

Context: ...pad_index = config.pad_index         dim = config.emb_dim          if config.asm is False:             self...

[View in documentation](modeling_flaubert.py_docs.md)

### `embed_init_std`

Occurrences: 2

Context: ...       if self.config is not None and self.config.embed_init_std is not None:                 init.normal_(module....

[View in documentation](modeling_flaubert.py_docs.md)

### `empty_like`

Occurrences: 1

Context: ...elf.config.emb_dim,                     out=torch.empty_like(module.position_embeddings.weight),              ...

[View in documentation](modeling_flaubert.py_docs.md)

### `encoder_attn`

Occurrences: 2

Context: ...layer_norm15 = nn.ModuleList()         #     self.encoder_attn = nn.ModuleList()          for i in range(self.n_...

[View in documentation](modeling_flaubert.py_docs.md)

### `end_feature`

Occurrences: 1

Context: ...wer class.         """         # No dependency on end_feature so that we can obtain one single `cls_logits` for...

[View in documentation](modeling_flaubert.py_docs.md)

### `end_log_probs`

Occurrences: 2

Context: ...t_states=start_states, p_mask=p_mask)             end_log_probs = nn.functional.softmax(end_logits, dim=1)  # sha...

[View in documentation](modeling_flaubert.py_docs.md)

### `end_logits`

Occurrences: 14

Context: ... = FlaubertPoolerStartLogits(config)         self.end_logits = FlaubertPoolerEndLogits(config)         self.an...

[View in documentation](modeling_flaubert.py_docs.md)

### `end_loss`

Occurrences: 5

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_flaubert.py_docs.md)

### `end_n_top`

Occurrences: 14

Context: ...f shape `(batch_size, config.start_n_top * config.end_n_top)`, *optional*, returned if `start_positions` or `...

[View in documentation](modeling_flaubert.py_docs.md)

### `end_positions`

Occurrences: 31

Context: ...ptional*, returned if both `start_positions` and `end_positions` are provided):         Classification loss as th...

[View in documentation](modeling_flaubert.py_docs.md)

### `end_top_index`

Occurrences: 12

Context: ...nd token possibilities         (beam-search).     end_top_index (`torch.LongTensor` of shape `(batch_size, config...

[View in documentation](modeling_flaubert.py_docs.md)

### `end_top_log_probs`

Occurrences: 12

Context: ..._top start token possibilities (beam-search).     end_top_log_probs (`torch.FloatTensor` of shape `(batch_size, confi...

[View in documentation](modeling_flaubert.py_docs.md)

### `eos_index`

Occurrences: 2

Context: ...       self.n_words = config.n_words         self.eos_index = config.eos_index         self.pad_index = confi...

[View in documentation](modeling_flaubert.py_docs.md)

### `expand_as`

Occurrences: 3

Context: ...en)         mask = (mask == 0).view(mask_reshape).expand_as(scores)  # (bs, n_heads, qlen, klen)         scor...

[View in documentation](modeling_flaubert.py_docs.md)

### `ff_chunk`

Occurrences: 2

Context: ...t):         return apply_chunking_to_forward(self.ff_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_flaubert.py_docs.md)

### `first_dropout`

Occurrences: 3

Context: ...ctivation_string else nn.Identity()          self.first_dropout = nn.Identity()         if hasattr(config, "summa...

[View in documentation](modeling_flaubert.py_docs.md)

### `forward`

Occurrences: 17

Context: ...      self.out_lin = nn.Linear(dim, dim)      def forward(         self,         input,         mask,      ...

[View in documentation](modeling_flaubert.py_docs.md)

### `from`

Occurrences: 47

Context: ...rch Flaubert model, based on XLM."""  import math from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_flaubert.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("FacebookAI/xlm-mlm-en-2048")         >>> model =...

[View in documentation](modeling_flaubert.py_docs.md)

### `full_like`

Occurrences: 2

Context: ..._index is None:                 cls_index = torch.full_like(                     hidden_states[..., :1, :],  ...

[View in documentation](modeling_flaubert.py_docs.md)

### `gelu`

Occurrences: 2

Context: ...initialization as init from ...activations import gelu, get_activation from ...cache_utils import Dynami...

[View in documentation](modeling_flaubert.py_docs.md)

### `gelu_activation`

Occurrences: 1

Context: ...idden, out_dim)         self.act = gelu if config.gelu_activation else nn.functional.relu         self.chunk_size_f...

[View in documentation](modeling_flaubert.py_docs.md)

### `get_activation`

Occurrences: 2

Context: ...lization as init from ...activations import gelu, get_activation from ...cache_utils import DynamicCache, EncoderD...

[View in documentation](modeling_flaubert.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...rom transformers.models.xlm.modeling_xlm.XLMModel.get_input_embeddings     def get_input_embeddings(self):         retur...

[View in documentation](modeling_flaubert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...flaubert import FlaubertConfig   logger = logging.get_logger(__name__)   # Copied from transformers.models.xlm...

[View in documentation](modeling_flaubert.py_docs.md)

### `get_masks`

Occurrences: 3

Context: ... Copied from transformers.models.xlm.modeling_xlm.get_masks def get_masks(slen, lengths, causal, padding_mask...

[View in documentation](modeling_flaubert.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self):         return self.pred_layer.proj      d...

[View in documentation](modeling_flaubert.py_docs.md)

### `get_seq_length`

Occurrences: 1

Context: ...ids is not None:             _slen = slen - cache.get_seq_length()             input_ids = input_ids[:, -_slen:]  ...

[View in documentation](modeling_flaubert.py_docs.md)

### `head_bias`

Occurrences: 1

Context: ...  div_value=config.asm_div_value,                 head_bias=True,  # default is False             )      def ...

[View in documentation](modeling_flaubert.py_docs.md)

### `head_dim`

Occurrences: 8

Context: ...= dim         self.n_heads = n_heads         self.head_dim = dim // n_heads         self.dropout = config.at...

[View in documentation](modeling_flaubert.py_docs.md)

### `hidden_dim`

Occurrences: 2

Context: ...m = config.emb_dim  # 512 by default         self.hidden_dim = self.dim * 4  # 2048 by default         self.n_...

[View in documentation](modeling_flaubert.py_docs.md)

### `hidden_size`

Occurrences: 27

Context: ...nfig used by the model, will be used to grab the `hidden_size` of the model.     """      def __init__(self, co...

[View in documentation](modeling_flaubert.py_docs.md)

### `hidden_states`

Occurrences: 56

Context: ...g.hidden_size, 1)      def forward(         self, hidden_states: torch.FloatTensor, p_mask: Optional[torch.FloatT...

[View in documentation](modeling_flaubert.py_docs.md)

### `hidden_states_expanded`

Occurrences: 2

Context: ... shape (bsz, slen, start_n_top, hsz)              hidden_states_expanded = hidden_states.unsqueeze(2).expand_as(          ...

[View in documentation](modeling_flaubert.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_flaubert.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_flaubert.py_docs.md)

### `in_dim`

Occurrences: 2

Context: ...TransformerFFN(nn.Module):     def __init__(self, in_dim, dim_hidden, out_dim, config):         super().__...

[View in documentation](modeling_flaubert.py_docs.md)

### `in_features`

Occurrences: 1

Context: ... = nn.AdaptiveLogSoftmaxWithLoss(                 in_features=dim,                 n_classes=config.n_words,   ...

[View in documentation](modeling_flaubert.py_docs.md)

### `init_std`

Occurrences: 2

Context: ...       if self.config is not None and self.config.init_std is not None:                 init.normal_(module....

[View in documentation](modeling_flaubert.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import gelu, get_acti...

[View in documentation](modeling_flaubert.py_docs.md)

### `input_ids`

Occurrences: 56

Context: ...e:             langs_list = None         return {"input_ids": inputs_list, "attention_mask": attns_list, "lan...

[View in documentation](modeling_flaubert.py_docs.md)

### `inputs_embeds`

Occurrences: 32

Context: ...nal[dict[str, torch.FloatTensor]] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,         outp...

[View in documentation](modeling_flaubert.py_docs.md)

### `inputs_list`

Occurrences: 2

Context: ...    @property     def dummy_inputs(self):         inputs_list = torch.tensor([[7, 6, 0, 0, 1], [1, 2, 3, 0, 0],...

[View in documentation](modeling_flaubert.py_docs.md)

### `is_cross_attention`

Occurrences: 6

Context: ...len)         bs, qlen, dim = input.size()         is_cross_attention = kv is not None         mask_reshape = (bs, 1, q...

[View in documentation](modeling_flaubert.py_docs.md)

### `is_decoder`

Occurrences: 6

Context: ... self.is_encoder = config.is_encoder         self.is_decoder = not config.is_encoder         if self.is_decode...

[View in documentation](modeling_flaubert.py_docs.md)

### `is_encoder`

Occurrences: 4

Context: ...odel):     def __init__(self, config):  # , dico, is_encoder, with_output):         super().__init__(config)  ...

[View in documentation](modeling_flaubert.py_docs.md)

### `is_impossible`

Occurrences: 13

Context: ...on loss as the sum of start token, end token (and is_impossible if provided) classification         losses.     s...

[View in documentation](modeling_flaubert.py_docs.md)

### `is_updated`

Occurrences: 4

Context: ...ance(cache, EncoderDecoderCache):                 is_updated = cache.is_updated.get(self.layer_id)            ...

[View in documentation](modeling_flaubert.py_docs.md)

### `k_lin`

Occurrences: 2

Context: ...    self.q_lin = nn.Linear(dim, dim)         self.k_lin = nn.Linear(dim, dim)         self.v_lin = nn.Lin...

[View in documentation](modeling_flaubert.py_docs.md)

### `key_cache`

Occurrences: 1

Context: ...s_attentions             k = curr_past_key_values.key_cache[self.layer_id]             v = curr_past_key_valu...

[View in documentation](modeling_flaubert.py_docs.md)

### `lang_embeddings`

Occurrences: 2

Context: ...ngs > 1 and config.use_lang_emb:             self.lang_embeddings = nn.Embedding(self.n_langs, self.dim)         se...

[View in documentation](modeling_flaubert.py_docs.md)

### `lang_id`

Occurrences: 4

Context: ...mask_token_id = self.config.mask_token_id         lang_id = self.config.lang_id          effective_batch_si...

[View in documentation](modeling_flaubert.py_docs.md)

### `langs_list`

Occurrences: 3

Context: ...lang_emb and self.config.n_langs > 1:             langs_list = torch.tensor([[1, 1, 0, 0, 1], [1, 1, 1, 0, 0],...

[View in documentation](modeling_flaubert.py_docs.md)

### `last_dropout`

Occurrences: 3

Context: ...opout(config.summary_first_dropout)          self.last_dropout = nn.Identity()         if hasattr(config, "summa...

[View in documentation](modeling_flaubert.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...if v is not None)          return BaseModelOutput(last_hidden_state=tensor, hidden_states=hidden_states, attentions=a...

[View in documentation](modeling_flaubert.py_docs.md)

### `layer_id`

Occurrences: 6

Context: ...int = 0):         super().__init__()         self.layer_id = layer_idx         self.dim = dim         self.n...

[View in documentation](modeling_flaubert.py_docs.md)

### `layer_idx`

Occurrences: 3

Context: ...le):     def __init__(self, n_heads, dim, config, layer_idx: int = 0):         super().__init__()         sel...

[View in documentation](modeling_flaubert.py_docs.md)

### `layer_norm_emb`

Occurrences: 2

Context: ...elf.dim, padding_idx=self.pad_index)         self.layer_norm_emb = nn.LayerNorm(self.dim, eps=config.layer_norm_ep...

[View in documentation](modeling_flaubert.py_docs.md)

### `layer_norm_eps`

Occurrences: 7

Context: ...d to grab the `hidden_size` of the model and the `layer_norm_eps`             to use.     """      def __init__(se...

[View in documentation](modeling_flaubert.py_docs.md)

### `log_prob`

Occurrences: 1

Context: ...puts         else:             scores = self.proj.log_prob(x)             outputs = (scores,) + outputs     ...

[View in documentation](modeling_flaubert.py_docs.md)

### `logits_proj`

Occurrences: 2

Context: ...ry = FlaubertSequenceSummary(config)         self.logits_proj = nn.Linear(config.num_labels, 1)          # Init...

[View in documentation](modeling_flaubert.py_docs.md)

### `loss_fct`

Occurrences: 17

Context: ...ions=start_positions, p_mask=p_mask)              loss_fct = CrossEntropyLoss()             start_loss = los...

[View in documentation](modeling_flaubert.py_docs.md)

### `loss_fct_cls`

Occurrences: 2

Context: ...t_positions, cls_index=cls_index)                 loss_fct_cls = nn.BCEWithLogitsLoss()                 cls_loss...

[View in documentation](modeling_flaubert.py_docs.md)

### `mask_reshape`

Occurrences: 2

Context: ...      is_cross_attention = kv is not None         mask_reshape = (bs, 1, qlen, -1) if mask.dim() == 3 else (bs, ...

[View in documentation](modeling_flaubert.py_docs.md)

### `mask_token`

Occurrences: 2

Context: ...effective_batch_size = input_ids.shape[0]         mask_token = torch.full((effective_batch_size, 1), mask_toke...

[View in documentation](modeling_flaubert.py_docs.md)

### `mask_token_id`

Occurrences: 3

Context: ...     # Overwritten -- uses a language id          mask_token_id = self.config.mask_token_id         lang_id = sel...

[View in documentation](modeling_flaubert.py_docs.md)

### `masked_fill_`

Occurrences: 1

Context: ...ores)  # (bs, n_heads, qlen, klen)         scores.masked_fill_(mask, torch.finfo(scores.dtype).min)  # (bs, n_he...

[View in documentation](modeling_flaubert.py_docs.md)

### `math`

Occurrences: 2

Context: ..."PyTorch Flaubert model, based on XLM."""  import math from collections.abc import Callable from datacla...

[View in documentation](modeling_flaubert.py_docs.md)

### `max_position_embeddings`

Occurrences: 4

Context: ...oidal_embeddings(                     self.config.max_position_embeddings,                     self.config.emb_dim,        ...

[View in documentation](modeling_flaubert.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_outputs import (     BaseModelOutput,     MaskedLMOutput,...

[View in documentation](modeling_flaubert.py_docs.md)

### `modeling_utils`

Occurrences: 2

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...pytorch_utils impo...

[View in documentation](modeling_flaubert.py_docs.md)

### `modeling_xlm`

Occurrences: 20

Context: ...__name__)   # Copied from transformers.models.xlm.modeling_xlm.create_sinusoidal_embeddings def create_sinusoida...

[View in documentation](modeling_flaubert.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_flaubert.py_docs.md)

### `n_classes`

Occurrences: 1

Context: ...                 in_features=dim,                 n_classes=config.n_words,                 cutoffs=config.as...

[View in documentation](modeling_flaubert.py_docs.md)

### `n_heads`

Occurrences: 22

Context: ...iHeadAttention(nn.Module):     def __init__(self, n_heads, dim, config, layer_idx: int = 0):         super(...

[View in documentation](modeling_flaubert.py_docs.md)

### `n_langs`

Occurrences: 7

Context: ...      if self.config.use_lang_emb and self.config.n_langs > 1:             langs_list = torch.tensor([[1, 1...

[View in documentation](modeling_flaubert.py_docs.md)

### `n_layers`

Occurrences: 4

Context: ...ads = config.n_heads  # 8 by default         self.n_layers = config.n_layers         self.dropout = config.d...

[View in documentation](modeling_flaubert.py_docs.md)

### `n_pos`

Occurrences: 2

Context: ...oidal_embeddings def create_sinusoidal_embeddings(n_pos, dim, out):     position_enc = np.array([[pos / n...

[View in documentation](modeling_flaubert.py_docs.md)

### `n_words`

Occurrences: 9

Context: ...it__()         self.asm = config.asm         self.n_words = config.n_words         self.pad_index = config....

[View in documentation](modeling_flaubert.py_docs.md)

### `new_embeddings`

Occurrences: 4

Context: ...put_embeddings     def set_input_embeddings(self, new_embeddings):         self.embeddings = new_embeddings      @...

[View in documentation](modeling_flaubert.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...sk": attns_list, "langs": langs_list}      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_flaubert.py_docs.md)

### `num_choices`

Occurrences: 9

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modeling_flaubert.py_docs.md)

### `num_classes`

Occurrences: 3

Context: ...labels and config.num_labels > 0:                 num_classes = config.num_labels             else:            ...

[View in documentation](modeling_flaubert.py_docs.md)

### `num_labels`

Occurrences: 19

Context: ...) -- If `True`, the projection outputs to `config.num_labels` classes               (otherwise to `config.hidd...

[View in documentation](modeling_flaubert.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...aclass from typing import Optional, Union  import numpy as np import torch from torch import nn from torc...

[View in documentation](modeling_flaubert.py_docs.md)

### `out_dim`

Occurrences: 2

Context: ...dule):     def __init__(self, in_dim, dim_hidden, out_dim, config):         super().__init__()         self...

[View in documentation](modeling_flaubert.py_docs.md)

### `out_lin`

Occurrences: 2

Context: ...    self.v_lin = nn.Linear(dim, dim)         self.out_lin = nn.Linear(dim, dim)      def forward(         s...

[View in documentation](modeling_flaubert.py_docs.md)

### `output_attentions`

Occurrences: 30

Context: ...ask,         kv=None,         cache=None,         output_attentions=False,         cache_position=None,     ):       ...

[View in documentation](modeling_flaubert.py_docs.md)

### `output_hidden_states`

Occurrences: 26

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_flaubert.py_docs.md)

### `p_mask`

Occurrences: 31

Context: ...(         self, hidden_states: torch.FloatTensor, p_mask: Optional[torch.FloatTensor] = None     ) -> torc...

[View in documentation](modeling_flaubert.py_docs.md)

### `pad_index`

Occurrences: 7

Context: ...       self.n_words = config.n_words         self.pad_index = config.pad_index         dim = config.emb_dim  ...

[View in documentation](modeling_flaubert.py_docs.md)

### `padding_idx`

Occurrences: 3

Context: ...call, so it looses the flag             if module.padding_idx is not None and not getattr(module.weight, "_is_h...

[View in documentation](modeling_flaubert.py_docs.md)

### `padding_mask`

Occurrences: 4

Context: ...lm.get_masks def get_masks(slen, lengths, causal, padding_mask=None):     """     Generate hidden states mask, a...

[View in documentation](modeling_flaubert.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...s:             init.copy_(                 module.position_embeddings.weight,                 create_sinusoidal_embeddi...

[View in documentation](modeling_flaubert.py_docs.md)

### `position_enc`

Occurrences: 3

Context: ...reate_sinusoidal_embeddings(n_pos, dim, out):     position_enc = np.array([[pos / np.power(10000, 2 * (j // 2) /...

[View in documentation](modeling_flaubert.py_docs.md)

### `position_ids`

Occurrences: 40

Context: ...False)         self.register_buffer(             "position_ids", torch.arange(config.max_position_embeddings).ex...

[View in documentation](modeling_flaubert.py_docs.md)

### `post_init`

Occurrences: 7

Context: ...e weights and apply final processing         self.post_init()          self.layerdrop = getattr(config, "laye...

[View in documentation](modeling_flaubert.py_docs.md)

### `pre_norm`

Occurrences: 4

Context: ... = getattr(config, "layerdrop", 0.0)         self.pre_norm = getattr(config, "pre_norm", False)         self...

[View in documentation](modeling_flaubert.py_docs.md)

### `pred_layer`

Occurrences: 5

Context: ...del, GenerationMixin):     _tied_weights_keys = {"pred_layer.proj.weight": "transformer.embeddings.weight"}   ...

[View in documentation](modeling_flaubert.py_docs.md)

### `prepare_inputs_for_generation`

Occurrences: 1

Context: ...   self.pred_layer.proj = new_embeddings      def prepare_inputs_for_generation(self, input_ids, **kwargs):         # Overwritten...

[View in documentation](modeling_flaubert.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_flaubert.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ... ...modeling_utils import PreTrainedModel from ...pytorch_utils import apply_chunking_to_forward from ...utils im...

[View in documentation](modeling_flaubert.py_docs.md)

### `q_lin`

Occurrences: 2

Context: ...assert self.dim % self.n_heads == 0          self.q_lin = nn.Linear(dim, dim)         self.k_lin = nn.Lin...

[View in documentation](modeling_flaubert.py_docs.md)

### `qa_outputs`

Occurrences: 4

Context: ....transformer = FlaubertModel(config)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_flaubert.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...= getattr(config, "pre_norm", False)         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_flaubert.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ... in range(dim)] for pos in range(n_pos)])     out.requires_grad = False     out[:, 0::2] = torch.FloatTensor(np.s...

[View in documentation](modeling_flaubert.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ...        logits = self.logits_proj(logits)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_flaubert.py_docs.md)

### `return_dict`

Occurrences: 52

Context: ...mask: Optional[torch.FloatTensor] = None,         return_dict: bool = False,     ) -> Union[FlaubertSquadHeadOu...

[View in documentation](modeling_flaubert.py_docs.md)

### `self_attention_cache`

Occurrences: 1

Context: ...                     curr_past_key_values = cache.self_attention_cache             else:                 curr_past_key_v...

[View in documentation](modeling_flaubert.py_docs.md)

### `seq_len`

Occurrences: 10

Context: ...tates (`torch.FloatTensor` of shape `(batch_size, seq_len, hidden_size)`):                 The final hidden...

[View in documentation](modeling_flaubert.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1      def forward(self, input):         return...

[View in documentation](modeling_flaubert.py_docs.md)

### `sequence`

Occurrences: 18

Context: ...ule):     """     Compute SQuAD start logits from sequence hidden states.      Args:         config ([`Flaub...

[View in documentation](modeling_flaubert.py_docs.md)

### `sequence_length`

Occurrences: 14

Context: ... langs (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             A parallel sequence o...

[View in documentation](modeling_flaubert.py_docs.md)

### `sequence_output`

Occurrences: 6

Context: ...      return_dict=return_dict,         )          sequence_output = outputs[0]          sequence_output = self.drop...

[View in documentation](modeling_flaubert.py_docs.md)

### `sequence_summary`

Occurrences: 4

Context: ....transformer = FlaubertModel(config)         self.sequence_summary = FlaubertSequenceSummary(config)          # Init...

[View in documentation](modeling_flaubert.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ...rom transformers.models.xlm.modeling_xlm.XLMModel.set_input_embeddings     def set_input_embeddings(self, new_embeddings...

[View in documentation](modeling_flaubert.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...lf):         return self.pred_layer.proj      def set_output_embeddings(self, new_embeddings):         self.pred_layer.pr...

[View in documentation](modeling_flaubert.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_flaubert.py_docs.md)

### `sinusoidal_embeddings`

Occurrences: 1

Context: ...isinstance(module, FlaubertModel) and self.config.sinusoidal_embeddings:             init.copy_(                 module.p...

[View in documentation](modeling_flaubert.py_docs.md)

### `src_enc`

Occurrences: 5

Context: ...e self.config.use_return_dict          # removed: src_enc=None, src_len=None         if input_ids is not No...

[View in documentation](modeling_flaubert.py_docs.md)

### `src_len`

Occurrences: 4

Context: ...use_return_dict          # removed: src_enc=None, src_len=None         if input_ids is not None:           ...

[View in documentation](modeling_flaubert.py_docs.md)

### `src_mask`

Occurrences: 1

Context: ...is_decoder and src_enc is not None:         #     src_mask = torch.arange(src_len.max(), dtype=torch.long, d...

[View in documentation](modeling_flaubert.py_docs.md)

### `start_log_probs`

Occurrences: 3

Context: ...bsz, slen, hsz = hidden_states.size()             start_log_probs = nn.functional.softmax(start_logits, dim=-1)  # ...

[View in documentation](modeling_flaubert.py_docs.md)

### `start_logits`

Occurrences: 13

Context: ...  self.end_n_top = config.end_n_top          self.start_logits = FlaubertPoolerStartLogits(config)         self....

[View in documentation](modeling_flaubert.py_docs.md)

### `start_loss`

Occurrences: 5

Context: ...        loss_fct = CrossEntropyLoss()             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_flaubert.py_docs.md)

### `start_n_top`

Occurrences: 28

Context: ...`torch.FloatTensor` of shape `(batch_size, config.start_n_top)`, *optional*, returned if `start_positions` or `...

[View in documentation](modeling_flaubert.py_docs.md)

### `start_positions`

Occurrences: 55

Context: ...r` of shape `(1,)`, *optional*, returned if both `start_positions` and `end_positions` are provided):         Class...

[View in documentation](modeling_flaubert.py_docs.md)

### `start_states`

Occurrences: 27

Context: ...        hidden_states: torch.FloatTensor,         start_states: Optional[torch.FloatTensor] = None,         star...

[View in documentation](modeling_flaubert.py_docs.md)

### `start_top_index`

Occurrences: 11

Context: ..._top start token possibilities (beam-search).     start_top_index (`torch.LongTensor` of shape `(batch_size, config...

[View in documentation](modeling_flaubert.py_docs.md)

### `start_top_index_exp`

Occurrences: 2

Context: ...        )  # shape (bsz, start_n_top)             start_top_index_exp = start_top_index.unsqueeze(-1).expand(-1, -1, hs...

[View in documentation](modeling_flaubert.py_docs.md)

### `start_top_log_probs`

Occurrences: 10

Context: ...e if provided) classification         losses.     start_top_log_probs (`torch.FloatTensor` of shape `(batch_size, confi...

[View in documentation](modeling_flaubert.py_docs.md)

### `summary_activation`

Occurrences: 2

Context: ...herwise to `config.hidden_size`).             - **summary_activation** (`Optional[str]`) -- Set to `"tanh"` to add a t...

[View in documentation](modeling_flaubert.py_docs.md)

### `summary_first_dropout`

Occurrences: 4

Context: ...or `None` will add no activation.             - **summary_first_dropout** (`float`) -- Optional dropout probability befor...

[View in documentation](modeling_flaubert.py_docs.md)

### `summary_last_dropout`

Occurrences: 4

Context: ...re the projection and activation.             - **summary_last_dropout** (`float`)-- Optional dropout probability after ...

[View in documentation](modeling_flaubert.py_docs.md)

### `summary_proj_to_labels`

Occurrences: 3

Context: ...tion after the vector extraction.             - **summary_proj_to_labels** (`bool`) -- If `True`, the projection outputs t...

[View in documentation](modeling_flaubert.py_docs.md)

### `summary_type`

Occurrences: 10

Context: ...for the default values it uses):              - **summary_type** (`str`) -- The method to use to make this summa...

[View in documentation](modeling_flaubert.py_docs.md)

### `summary_use_proj`

Occurrences: 3

Context: ...ed now, use multi-head attention              - **summary_use_proj** (`bool`) -- Add a projection after the vector e...

[View in documentation](modeling_flaubert.py_docs.md)

### `tensor_normalized`

Occurrences: 4

Context: ...orm1[i](tensor)             else:                 tensor_normalized = self.layer_norm1[i](tensor)                 att...

[View in documentation](modeling_flaubert.py_docs.md)

### `token_type_ids`

Occurrences: 26

Context: ...    langs: Optional[torch.Tensor] = None,         token_type_ids: Optional[torch.LongTensor] = None,         posit...

[View in documentation](modeling_flaubert.py_docs.md)

### `torch`

Occurrences: 215

Context: ...import Optional, Union  import numpy as np import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_flaubert.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...umpy as np import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_flaubert.py_docs.md)

### `total_loss`

Occurrences: 9

Context: ...= loss_fct(end_logits, end_positions)             total_loss = (start_loss + end_loss) / 2              if cls...

[View in documentation](modeling_flaubert.py_docs.md)

### `transformer.models.xlm.modeling_xlm.XLMForQuestionAnsweringOutput`

Occurrences: 1

Context: ...dels using a `SquadHead`.     """ ) # Copied from transformer.models.xlm.modeling_xlm.XLMForQuestionAnsweringOutput with XLM->Flaubert class FlaubertForQuestionAnswe...

[View in documentation](modeling_flaubert.py_docs.md)

### `transformer_outputs`

Occurrences: 25

Context: ...ot None else self.config.use_return_dict          transformer_outputs = self.transformer(             input_ids,       ...

[View in documentation](modeling_flaubert.py_docs.md)

### `transformers`

Occurrences: 20

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.xlm.modeling_xlm.create_sinusoidal_embeddi...

[View in documentation](modeling_flaubert.py_docs.md)

### `transformers.models.xlm.modeling_xlm.MultiHeadAttention`

Occurrences: 1

Context: ...slen)      return mask, attn_mask   # Copied from transformers.models.xlm.modeling_xlm.MultiHeadAttention class MultiHeadAttention(nn.Module):     def __in...

[View in documentation](modeling_flaubert.py_docs.md)

### `transformers.models.xlm.modeling_xlm.TransformerFFN`

Occurrences: 1

Context: ...(weights,)         return outputs   # Copied from transformers.models.xlm.modeling_xlm.TransformerFFN class TransformerFFN(nn.Module):     def __init__...

[View in documentation](modeling_flaubert.py_docs.md)

### `transformers.models.xlm.modeling_xlm.XLMForMultipleChoice`

Occurrences: 1

Context: ...ntions,         )   @auto_docstring # Copied from transformers.models.xlm.modeling_xlm.XLMForMultipleChoice with XLM_INPUTS->FLAUBERT_INPUTS,XLM->Flaubert cl...

[View in documentation](modeling_flaubert.py_docs.md)

### `transformers.models.xlm.modeling_xlm.XLMForQuestionAnswering`

Occurrences: 1

Context: ...atTensor]] = None   @auto_docstring # Copied from transformers.models.xlm.modeling_xlm.XLMForQuestionAnswering with XLM_INPUTS->FLAUBERT_INPUTS,XLM->Flaubert cl...

[View in documentation](modeling_flaubert.py_docs.md)

### `transformers.models.xlm.modeling_xlm.XLMForQuestionAnsweringSimple`

Occurrences: 1

Context: ...` and `span end logits`).     """ ) # Copied from transformers.models.xlm.modeling_xlm.XLMForQuestionAnsweringSimple with XLM_INPUTS->FLAUBERT_INPUTS,XLM->Flaubert cl...

[View in documentation](modeling_flaubert.py_docs.md)

### `transformers.models.xlm.modeling_xlm.XLMForSequenceClassification`

Occurrences: 1

Context: ...     e.g. for GLUE tasks.     """ ) # Copied from transformers.models.xlm.modeling_xlm.XLMForSequenceClassification with XLM_INPUTS->FLAUBERT_INPUTS,XLM->Flaubert cl...

[View in documentation](modeling_flaubert.py_docs.md)

### `transformers.models.xlm.modeling_xlm.XLMForTokenClassification`

Occurrences: 1

Context: ...ntions,         )   @auto_docstring # Copied from transformers.models.xlm.modeling_xlm.XLMForTokenClassification with XLM_INPUTS->FLAUBERT_INPUTS,XLM->Flaubert cl...

[View in documentation](modeling_flaubert.py_docs.md)

### `transformers.models.xlm.modeling_xlm.XLMModel.get_input_embeddings`

Occurrences: 1

Context: ...)), persistent=False         )      # Copied from transformers.models.xlm.modeling_xlm.XLMModel.get_input_embeddings     def get_input_embeddings(self):         retur...

[View in documentation](modeling_flaubert.py_docs.md)

### `transformers.models.xlm.modeling_xlm.XLMModel.set_input_embeddings`

Occurrences: 1

Context: ...        return self.embeddings      # Copied from transformers.models.xlm.modeling_xlm.XLMModel.set_input_embeddings     def set_input_embeddings(self, new_embeddings...

[View in documentation](modeling_flaubert.py_docs.md)

### `transformers.models.xlm.modeling_xlm.XLMPoolerAnswerClass`

Occurrences: 1

Context: ...- 1e30 * p_mask          return x   # Copied from transformers.models.xlm.modeling_xlm.XLMPoolerAnswerClass with XLM->Flaubert class FlaubertPoolerAnswerClas...

[View in documentation](modeling_flaubert.py_docs.md)

### `transformers.models.xlm.modeling_xlm.XLMPoolerEndLogits`

Occurrences: 1

Context: ...- 1e30 * p_mask          return x   # Copied from transformers.models.xlm.modeling_xlm.XLMPoolerEndLogits with XLM->Flaubert class FlaubertPoolerEndLogits(...

[View in documentation](modeling_flaubert.py_docs.md)

### `transformers.models.xlm.modeling_xlm.XLMPoolerStartLogits`

Occurrences: 1

Context: ...ptional[torch.FloatTensor] = None   # Copied from transformers.models.xlm.modeling_xlm.XLMPoolerStartLogits with XLM->Flaubert class FlaubertPoolerStartLogit...

[View in documentation](modeling_flaubert.py_docs.md)

### `transformers.models.xlm.modeling_xlm.XLMPreTrainedModel`

Occurrences: 1

Context: ...    return output   @auto_docstring # Copied from transformers.models.xlm.modeling_xlm.XLMPreTrainedModel with XLM->Flaubert class FlaubertPreTrainedModel(...

[View in documentation](modeling_flaubert.py_docs.md)

### `transformers.models.xlm.modeling_xlm.XLMPredLayer`

Occurrences: 1

Context: ...any specific head on top.     """ ) # Copied from transformers.models.xlm.modeling_xlm.XLMPredLayer with XLM->Flaubert class FlaubertPredLayer(nn.Mod...

[View in documentation](modeling_flaubert.py_docs.md)

### `transformers.models.xlm.modeling_xlm.XLMSQuADHead`

Occurrences: 1

Context: ...(x).squeeze(-1)          return x   # Copied from transformers.models.xlm.modeling_xlm.XLMSQuADHead with XLM->Flaubert class FlaubertSQuADHead(nn.Mod...

[View in documentation](modeling_flaubert.py_docs.md)

### `transformers.models.xlm.modeling_xlm.XLMSequenceSummary`

Occurrences: 1

Context: ...its=cls_logits,                 )   # Copied from transformers.models.xlm.modeling_xlm.XLMSequenceSummary with XLM->Flaubert class FlaubertSequenceSummary(...

[View in documentation](modeling_flaubert.py_docs.md)

### `transformers.models.xlm.modeling_xlm.XLMSquadHeadOutput`

Occurrences: 1

Context: ...tils.FlaubertSQuADHead`].     """ ) # Copied from transformers.models.xlm.modeling_xlm.XLMSquadHeadOutput with XLM->Flaubert class FlaubertSquadHeadOutput(...

[View in documentation](modeling_flaubert.py_docs.md)

### `transformers.models.xlm.modeling_xlm.create_sinusoidal_embeddings`

Occurrences: 1

Context: ...er = logging.get_logger(__name__)   # Copied from transformers.models.xlm.modeling_xlm.create_sinusoidal_embeddings def create_sinusoidal_embeddings(n_pos, dim, out)...

[View in documentation](modeling_flaubert.py_docs.md)

### `transformers.models.xlm.modeling_xlm.get_masks`

Occurrences: 1

Context: ...     out.detach_()     return out   # Copied from transformers.models.xlm.modeling_xlm.get_masks def get_masks(slen, lengths, causal, padding_mask...

[View in documentation](modeling_flaubert.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...s = nn.functional.softmax(scores.float(), dim=-1).type_as(scores)  # (bs, n_heads, qlen, klen)         weig...

[View in documentation](modeling_flaubert.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_flaubert.py_docs.md)

### `use_lang_emb`

Occurrences: 5

Context: ..., 0, 0], [1, 0, 0, 1, 1]])         if self.config.use_lang_emb and self.config.n_langs > 1:             langs_li...

[View in documentation](modeling_flaubert.py_docs.md)

### `use_return_dict`

Occurrences: 7

Context: ..._dict if return_dict is not None else self.config.use_return_dict          # removed: src_enc=None, src_len=None   ...

[View in documentation](modeling_flaubert.py_docs.md)

### `v_lin`

Occurrences: 2

Context: ...    self.k_lin = nn.Linear(dim, dim)         self.v_lin = nn.Linear(dim, dim)         self.out_lin = nn.L...

[View in documentation](modeling_flaubert.py_docs.md)

### `value_cache`

Occurrences: 1

Context: ...lf.layer_id]             v = curr_past_key_values.value_cache[self.layer_id]         else:             k = self...

[View in documentation](modeling_flaubert.py_docs.md)

### `value_states`

Occurrences: 2

Context: ... generated id, we can subsequently re-use all key/value_states from cache                     curr_past_key_valu...

[View in documentation](modeling_flaubert.py_docs.md)

### `vocab_size`

Occurrences: 2

Context: ...s` Indices are selected in `[-100, 0, ..., config.vocab_size]` All labels set to `-100`             are ignore...

[View in documentation](modeling_flaubert.py_docs.md)

### `with_output`

Occurrences: 3

Context: ...ef __init__(self, config):  # , dico, is_encoder, with_output):         super().__init__(config)          # enc...

[View in documentation](modeling_flaubert.py_docs.md)

