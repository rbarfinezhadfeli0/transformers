# Keywords: modeling_distilbert.py

**File**: `src/transformers/models/distilbert/modeling_distilbert.py`
**Keywords extracted**: 191

---

## Keyword Index

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_distilbert.py_docs.md)

### `AutoTokenizer`

Occurrences: 6

Context: ...ary.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_distilbert.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_distilbert.py_docs.md)

### `BaseModelOutput`

Occurrences: 4

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutput,     MaskedLMOutput,     MultipleChoiceModelOutpu...

[View in documentation](modeling_distilbert.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...e-research/bert) """  from collections.abc import Callable from typing import Optional, Union  import numpy ...

[View in documentation](modeling_distilbert.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 6

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_distilbert.py_docs.md)

### `DistilBert`

Occurrences: 2

Context: ...    )   @auto_docstring(     custom_intro="""     DistilBert Model with a `masked language modeling` head on t...

[View in documentation](modeling_distilbert.py_docs.md)

### `DistilBertConfig`

Occurrences: 2

Context: ...odel_inputs from .configuration_distilbert import DistilBertConfig   logger = logging.get_logger(__name__)   # UTILS...

[View in documentation](modeling_distilbert.py_docs.md)

### `DistilBertForMaskedLM`

Occurrences: 2

Context: ...d language modeling` head on top.     """ ) class DistilBertForMaskedLM(DistilBertPreTrainedModel):     _tied_weights_key...

[View in documentation](modeling_distilbert.py_docs.md)

### `DistilBertForMultipleChoice`

Occurrences: 4

Context: ...uts.attentions,         )   @auto_docstring class DistilBertForMultipleChoice(DistilBertPreTrainedModel):     def __init__(self...

[View in documentation](modeling_distilbert.py_docs.md)

### `DistilBertForQuestionAnswering`

Occurrences: 2

Context: ...put.attentions,         )   @auto_docstring class DistilBertForQuestionAnswering(DistilBertPreTrainedModel):     def __init__(self...

[View in documentation](modeling_distilbert.py_docs.md)

### `DistilBertForSequenceClassification`

Occurrences: 2

Context: ...oled output) e.g. for GLUE tasks.     """ ) class DistilBertForSequenceClassification(DistilBertPreTrainedModel):     def __init__(self...

[View in documentation](modeling_distilbert.py_docs.md)

### `DistilBertForTokenClassification`

Occurrences: 2

Context: ...put.attentions,         )   @auto_docstring class DistilBertForTokenClassification(DistilBertPreTrainedModel):     def __init__(self...

[View in documentation](modeling_distilbert.py_docs.md)

### `DistilBertModel`

Occurrences: 7

Context: ...         ),             )   @auto_docstring class DistilBertModel(DistilBertPreTrainedModel):     def __init__(self...

[View in documentation](modeling_distilbert.py_docs.md)

### `DistilBertPreTrainedModel`

Occurrences: 8

Context: ...R AND TASK SPECIFIC MODEL # @auto_docstring class DistilBertPreTrainedModel(PreTrainedModel):     config: DistilBertConfig   ...

[View in documentation](modeling_distilbert.py_docs.md)

### `DistilBertSelfAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class DistilBertSelfAttention(nn.Module):     def __init__(self, config: PreTra...

[View in documentation](modeling_distilbert.py_docs.md)

### `Embeddings`

Occurrences: 4

Context: ... 1::2]))     out.detach_()     return out   class Embeddings(nn.Module):     def __init__(self, config: PreTra...

[View in documentation](modeling_distilbert.py_docs.md)

### `Facebook`

Occurrences: 2

Context: ...ngFace Inc. team, The Google AI Language Team and Facebook, Inc. # # Licensed under the Apache License, Vers...

[View in documentation](modeling_distilbert.py_docs.md)

### `FloatTensor`

Occurrences: 7

Context: ...ut.requires_grad = False     out[:, 0::2] = torch.FloatTensor(np.sin(position_enc[:, 0::2]))     out[:, 1::2] =...

[View in documentation](modeling_distilbert.py_docs.md)

### `GatheredParameters`

Occurrences: 1

Context: ...    import deepspeed          with deepspeed.zero.GatheredParameters(out, modifier_rank=0):             if torch.distr...

[View in documentation](modeling_distilbert.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...bidirectional_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_distilbert.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2019-present, the HuggingFace Inc. team, The Google AI Language Team and Facebo...

[View in documentation](modeling_distilbert.py_docs.md)

### `LayerNorm`

Occurrences: 6

Context: ...ax_position_embeddings, config.dim)          self.LayerNorm = nn.LayerNorm(config.dim, eps=1e-12)         sel...

[View in documentation](modeling_distilbert.py_docs.md)

### `LongTensor`

Occurrences: 13

Context: ...sor] = None,         position_ids: Optional[torch.LongTensor] = None,     ) -> torch.Tensor:         if input_...

[View in documentation](modeling_distilbert.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ..._layers = config.n_layers         self.layer = nn.ModuleList([TransformerBlock(config) for _ in range(config.n...

[View in documentation](modeling_distilbert.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...rt (     BaseModelOutput,     MaskedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_distilbert.py_docs.md)

### `Optional`

Occurrences: 38

Context: ...ollections.abc import Callable from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_distilbert.py_docs.md)

### `PreTrainedConfig`

Occurrences: 12

Context: ...get_activation from ...configuration_utils import PreTrainedConfig from ...integrations.deepspeed import is_deepspee...

[View in documentation](modeling_distilbert.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...py...

[View in documentation](modeling_distilbert.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 8

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_distilbert.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...issions and # limitations under the License.  """ PyTorch DistilBERT model adapted in part from Facebook, I...

[View in documentation](modeling_distilbert.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_distilbert.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_distilbert.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_distilbert.py_docs.md)

### `Transformer`

Occurrences: 2

Context: ...ention_output)          return ffn_output   class Transformer(nn.Module):     def __init__(self, config: PreTra...

[View in documentation](modeling_distilbert.py_docs.md)

### `TransformerBlock`

Occurrences: 3

Context: ...     x = self.dropout(x)         return x   class TransformerBlock(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_distilbert.py_docs.md)

### `TransformersKwargs`

Occurrences: 11

Context: ...chunking_to_forward, ) from ...utils import (     TransformersKwargs,     auto_docstring,     logging, ) from ...utils...

[View in documentation](modeling_distilbert.py_docs.md)

### `Unpack`

Occurrences: 11

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import (     apply_chunking...

[View in documentation](modeling_distilbert.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...even multi-head attention nodes             raise ValueError(f"self.n_heads: {self.n_heads} must divide self.d...

[View in documentation](modeling_distilbert.py_docs.md)

### `__init__`

Occurrences: 22

Context: ...return out   class Embeddings(nn.Module):     def __init__(self, config: PreTrainedConfig):         super()....

[View in documentation](modeling_distilbert.py_docs.md)

### `_create_sinusoidal_embeddings`

Occurrences: 3

Context: ...stributed.get_rank() == 0:                 return _create_sinusoidal_embeddings(n_pos=n_pos, dim=dim, out=out)     else:         ...

[View in documentation](modeling_distilbert.py_docs.md)

### `_init_weights`

Occurrences: 2

Context: ...elfAttention,     }      @torch.no_grad()     def _init_weights(self, module: nn.Module):         """Initialize t...

[View in documentation](modeling_distilbert.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ... import Unpack from ...pytorch_utils import (     apply_chunking_to_forward, ) from ...utils import (     TransformersKwargs,...

[View in documentation](modeling_distilbert.py_docs.md)

### `attention_dropout`

Occurrences: 1

Context: ....dim)          self.dropout = nn.Dropout(p=config.attention_dropout)         self.is_causal = False      def forward(...

[View in documentation](modeling_distilbert.py_docs.md)

### `attention_head_size`

Occurrences: 3

Context: ..._heads         self.dim = config.dim         self.attention_head_size = self.dim // self.n_heads         self.scaling =...

[View in documentation](modeling_distilbert.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...tes).view(*hidden_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_distilbert.py_docs.md)

### `attention_mask`

Occurrences: 37

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_distilbert.py_docs.md)

### `attention_output`

Occurrences: 5

Context: ...ch.Tensor, ...]:         # Self-Attention         attention_output, _ = self.attention(             hidden_states,  ...

[View in documentation](modeling_distilbert.py_docs.md)

### `attn_output`

Occurrences: 10

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_distilbert.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_distilbert.py_docs.md)

### `auto_docstring`

Occurrences: 14

Context: ...rom ...utils import (     TransformersKwargs,     auto_docstring,     logging, ) from ...utils.generic import can_...

[View in documentation](modeling_distilbert.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...reTrainedModel):     config: DistilBertConfig     base_model_prefix = "distilbert"     supports_gradient_checkpointin...

[View in documentation](modeling_distilbert.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...         input_ids (`torch.LongTensor` of shape `(batch_size, num_choices)`):             Indices of input seq...

[View in documentation](modeling_distilbert.py_docs.md)

### `can_return_tuple`

Occurrences: 6

Context: ...ring,     logging, ) from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_distilber...

[View in documentation](modeling_distilbert.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ... ) from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_distilbert import DistilBertC...

[View in documentation](modeling_distilbert.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ...opout = nn.Dropout(p=config.dropout)         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_distilbert.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ttps://github.com/google-research/bert) """  from collections.abc import Callable from typing import Optional, Unio...

[View in documentation](modeling_distilbert.py_docs.md)

### `configuration_distilbert`

Occurrences: 1

Context: ...import can_return_tuple, check_model_inputs from .configuration_distilbert import DistilBertConfig   logger = logging.get_lo...

[View in documentation](modeling_distilbert.py_docs.md)

### `configuration_utils`

Occurrences: 1

Context: ...from ...activations import get_activation from ...configuration_utils import PreTrainedConfig from ...integrations.deep...

[View in documentation](modeling_distilbert.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 2

Context: ...pspeed_zero3_enabled from ...masking_utils import create_bidirectional_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_distilbert.py_docs.md)

### `create_sinusoidal_embeddings`

Occurrences: 3

Context: ...S AND BUILDING BLOCKS OF THE ARCHITECTURE #   def create_sinusoidal_embeddings(n_pos: int, dim: int, out: torch.Tensor):     if ...

[View in documentation](modeling_distilbert.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...       **kwargs,         )   @auto_docstring(     custom_intro="""     DistilBert Model with a `masked language ...

[View in documentation](modeling_distilbert.py_docs.md)

### `deepspeed`

Occurrences: 3

Context: ...tils import PreTrainedConfig from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...masking...

[View in documentation](modeling_distilbert.py_docs.md)

### `distilbert_output`

Occurrences: 8

Context: ... is computed (Cross-Entropy).         """         distilbert_output = self.distilbert(             input_ids=input_id...

[View in documentation](modeling_distilbert.py_docs.md)

### `dlbrt_output`

Occurrences: 4

Context: ...[0, ..., config.vocab_size]`.         """         dlbrt_output = self.distilbert(             input_ids=input_id...

[View in documentation](modeling_distilbert.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_distilbert.py_docs.md)

### `empty_like`

Occurrences: 1

Context: ...       self.config.dim,                     torch.empty_like(module.position_embeddings.weight),              ...

[View in documentation](modeling_distilbert.py_docs.md)

### `end_logits`

Occurrences: 6

Context: ...)  # (bs, max_query_len, 2)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_distilbert.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_distilbert.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...positions: Optional[torch.Tensor] = None,         end_positions: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_distilbert.py_docs.md)

### `expand_as`

Occurrences: 1

Context: ...         position_ids = position_ids.unsqueeze(0).expand_as(input_ids)  # (bs, max_seq_length)          posit...

[View in documentation](modeling_distilbert.py_docs.md)

### `ff_chunk`

Occurrences: 2

Context: ...or:         return apply_chunking_to_forward(self.ff_chunk, self.chunk_size_feed_forward, self.seq_len_dim, ...

[View in documentation](modeling_distilbert.py_docs.md)

### `ffn_output`

Occurrences: 4

Context: ...n_states)          # Feed Forward Network         ffn_output = self.ffn(attention_output)         ffn_output =...

[View in documentation](modeling_distilbert.py_docs.md)

### `forward`

Occurrences: 11

Context: ...and((1, -1)), persistent=False         )      def forward(         self,         input_ids: torch.Tensor,  ...

[View in documentation](modeling_distilbert.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("distilbert-base-cased")         >>> model = Dist...

[View in documentation](modeling_distilbert.py_docs.md)

### `get_activation`

Occurrences: 3

Context: ...initialization as init from ...activations import get_activation from ...configuration_utils import PreTrainedConf...

[View in documentation](modeling_distilbert.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ings.position_embeddings.to(self.device)      def get_input_embeddings(self) -> nn.Embedding:         return self.embedd...

[View in documentation](modeling_distilbert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ilbert import DistilBertConfig   logger = logging.get_logger(__name__)   # UTILS AND BUILDING BLOCKS OF THE AR...

[View in documentation](modeling_distilbert.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ..._embeddings(new_num_position_embeddings)      def get_output_embeddings(self) -> nn.Module:         return self.vocab_pro...

[View in documentation](modeling_distilbert.py_docs.md)

### `get_position_embeddings`

Occurrences: 11

Context: ...inal processing         self.post_init()      def get_position_embeddings(self) -> nn.Embedding:         """         Return...

[View in documentation](modeling_distilbert.py_docs.md)

### `get_rank`

Occurrences: 1

Context: ...odifier_rank=0):             if torch.distributed.get_rank() == 0:                 return _create_sinusoidal...

[View in documentation](modeling_distilbert.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...g) for _ in range(config.n_layers)])         self.gradient_checkpointing = False      def forward(         self,         h...

[View in documentation](modeling_distilbert.py_docs.md)

### `hidden_dim`

Occurrences: 2

Context: ...inear(in_features=config.dim, out_features=config.hidden_dim)         self.lin2 = nn.Linear(in_features=config...

[View in documentation](modeling_distilbert.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.attention_head_size)   ...

[View in documentation](modeling_distilbert.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ....FloatTensor` of shape `(batch_size, num_choices, hidden_size)`, *optional*):             Optionally, instead o...

[View in documentation](modeling_distilbert.py_docs.md)

### `hidden_state`

Occurrences: 4

Context: ...ict=True,             **kwargs,         )         hidden_state = distilbert_output[0]  # (bs, seq_len, dim)     ...

[View in documentation](modeling_distilbert.py_docs.md)

### `hidden_states`

Occurrences: 30

Context: ...l = False      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_distilbert.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...ndex)              loss_fct = nn.CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_distilbert.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_distilbert.py_docs.md)

### `in_features`

Occurrences: 6

Context: ...elf.dim} evenly")          self.q_lin = nn.Linear(in_features=config.dim, out_features=config.dim)         self...

[View in documentation](modeling_distilbert.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import get_activation...

[View in documentation](modeling_distilbert.py_docs.md)

### `input_embeds`

Occurrences: 5

Context: ...   self,         input_ids: torch.Tensor,         input_embeds: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_distilbert.py_docs.md)

### `input_ids`

Occurrences: 42

Context: ...        )      def forward(         self,         input_ids: torch.Tensor,         input_embeds: Optional[tor...

[View in documentation](modeling_distilbert.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...ersKwargs],     ) -> tuple[torch.Tensor]:         input_shape = hidden_states.shape[:-1]         hidden_shape =...

[View in documentation](modeling_distilbert.py_docs.md)

### `inputs_embeds`

Occurrences: 29

Context: ...tion_mask: Optional[torch.Tensor] = None,         inputs_embeds: Optional[torch.Tensor] = None,         position_...

[View in documentation](modeling_distilbert.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ....Dropout(p=config.attention_dropout)         self.is_causal = False      def forward(         self,         h...

[View in documentation](modeling_distilbert.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 2

Context: ...ainedConfig from ...integrations.deepspeed import is_deepspeed_zero3_enabled from ...masking_utils import create_bidirectional...

[View in documentation](modeling_distilbert.py_docs.md)

### `k_lin`

Occurrences: 2

Context: ...config.dim, out_features=config.dim)         self.k_lin = nn.Linear(in_features=config.dim, out_features=...

[View in documentation](modeling_distilbert.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...ates).view(*hidden_shape).transpose(1, 2)         key_layer = self.k_lin(hidden_states).view(*hidden_shape).t...

[View in documentation](modeling_distilbert.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...gs,             )          return BaseModelOutput(last_hidden_state=hidden_states)   # INTERFACE FOR ENCODER AND TASK...

[View in documentation](modeling_distilbert.py_docs.md)

### `layer_module`

Occurrences: 2

Context: ...gs],     ) -> Union[BaseModelOutput]:         for layer_module in self.layer:             hidden_states = layer_...

[View in documentation](modeling_distilbert.py_docs.md)

### `loss_fct`

Occurrences: 14

Context: ...fig.problem_type == "regression":                 loss_fct = MSELoss()                 if self.num_labels ==...

[View in documentation](modeling_distilbert.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...epspeed import is_deepspeed_zero3_enabled from ...masking_utils import create_bidirectional_mask from ...modeling...

[View in documentation](modeling_distilbert.py_docs.md)

### `max_position_embeddings`

Occurrences: 14

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.dim)          self.LayerNorm = nn.LayerNo...

[View in documentation](modeling_distilbert.py_docs.md)

### `max_query_len`

Occurrences: 5

Context: ...     hidden_states = distilbert_output[0]  # (bs, max_query_len, dim)          hidden_states = self.dropout(hidde...

[View in documentation](modeling_distilbert.py_docs.md)

### `max_seq_length`

Occurrences: 7

Context: ..._embeds = self.word_embeddings(input_ids)  # (bs, max_seq_length, dim)          seq_length = input_embeds.size(1) ...

[View in documentation](modeling_distilbert.py_docs.md)

### `mlm_loss`

Occurrences: 3

Context: ..._logits)  # (bs, seq_length, vocab_size)          mlm_loss = None         if labels is not None:            ...

[View in documentation](modeling_distilbert.py_docs.md)

### `mlm_loss_fct`

Occurrences: 2

Context: ...processing         self.post_init()          self.mlm_loss_fct = nn.CrossEntropyLoss()      def get_position_emb...

[View in documentation](modeling_distilbert.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...beddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_distilbert.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ...ng_utils import create_bidirectional_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_distilbert.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutput,     MaskedLMOutput,...

[View in documentation](modeling_distilbert.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_distilbert.py_docs.md)

### `modifier_rank`

Occurrences: 1

Context: ...      with deepspeed.zero.GatheredParameters(out, modifier_rank=0):             if torch.distributed.get_rank() =...

[View in documentation](modeling_distilbert.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_distilbert.py_docs.md)

### `n_heads`

Occurrences: 9

Context: ...it__()         self.config = config          self.n_heads = config.n_heads         self.dim = config.dim   ...

[View in documentation](modeling_distilbert.py_docs.md)

### `n_layers`

Occurrences: 3

Context: ...dConfig):         super().__init__()         self.n_layers = config.n_layers         self.layer = nn.ModuleL...

[View in documentation](modeling_distilbert.py_docs.md)

### `n_pos`

Occurrences: 8

Context: ...ARCHITECTURE #   def create_sinusoidal_embeddings(n_pos: int, dim: int, out: torch.Tensor):     if is_dee...

[View in documentation](modeling_distilbert.py_docs.md)

### `new_embeddings`

Occurrences: 4

Context: ...rd_embeddings      def set_input_embeddings(self, new_embeddings: nn.Embedding):         self.embeddings.word_embe...

[View in documentation](modeling_distilbert.py_docs.md)

### `new_num_position_embeddings`

Occurrences: 26

Context: ...eddings      def resize_position_embeddings(self, new_num_position_embeddings: int):         """         Resizes position embed...

[View in documentation](modeling_distilbert.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...ions": DistilBertSelfAttention,     }      @torch.no_grad()     def _init_weights(self, module: nn.Module):...

[View in documentation](modeling_distilbert.py_docs.md)

### `normalized_shape`

Occurrences: 2

Context: ...config)         self.sa_layer_norm = nn.LayerNorm(normalized_shape=config.dim, eps=1e-12)          self.ffn = FFN(co...

[View in documentation](modeling_distilbert.py_docs.md)

### `num_choices`

Occurrences: 19

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices)`):             Indices of input sequence tokens ...

[View in documentation](modeling_distilbert.py_docs.md)

### `num_labels`

Occurrences: 20

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.config = config ...

[View in documentation](modeling_distilbert.py_docs.md)

### `num_position_embeds_diff`

Occurrences: 5

Context: ... remove vectors from the end.         """         num_position_embeds_diff = new_num_position_embeddings - self.config.max_p...

[View in documentation](modeling_distilbert.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...llable from typing import Optional, Union  import numpy as np import torch from torch import nn from torc...

[View in documentation](modeling_distilbert.py_docs.md)

### `old_position_embeddings_weight`

Occurrences: 3

Context: ...embeddings = new_num_position_embeddings          old_position_embeddings_weight = self.embeddings.position_embeddings.weight.clon...

[View in documentation](modeling_distilbert.py_docs.md)

### `out_features`

Occurrences: 6

Context: ...   self.q_lin = nn.Linear(in_features=config.dim, out_features=config.dim)         self.k_lin = nn.Linear(in_fea...

[View in documentation](modeling_distilbert.py_docs.md)

### `out_lin`

Occurrences: 2

Context: ...config.dim, out_features=config.dim)         self.out_lin = nn.Linear(in_features=config.dim, out_features=...

[View in documentation](modeling_distilbert.py_docs.md)

### `output_layer_norm`

Occurrences: 2

Context: ...-12)          self.ffn = FFN(config)         self.output_layer_norm = nn.LayerNorm(normalized_shape=config.dim, eps=1...

[View in documentation](modeling_distilbert.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...config.vocab_size, config.dim, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_distilbert.py_docs.md)

### `padding_idx`

Occurrences: 1

Context: ...ngs = nn.Embedding(config.vocab_size, config.dim, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_distilbert.py_docs.md)

### `pooled_output`

Occurrences: 16

Context: ...istilbert_output[0]  # (bs, seq_len, dim)         pooled_output = hidden_state[:, 0]  # (bs, dim)         pooled_...

[View in documentation](modeling_distilbert.py_docs.md)

### `position_embeddings`

Occurrences: 14

Context: ...im, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_distilbert.py_docs.md)

### `position_enc`

Occurrences: 3

Context: ...ngs(n_pos: int, dim: int, out: torch.Tensor):     position_enc = np.array([[pos / np.power(10000, 2 * (j // 2) /...

[View in documentation](modeling_distilbert.py_docs.md)

### `position_ids`

Occurrences: 27

Context: ...opout)         self.register_buffer(             "position_ids", torch.arange(config.max_position_embeddings).ex...

[View in documentation](modeling_distilbert.py_docs.md)

### `post_init`

Occurrences: 6

Context: ...e weights and apply final processing         self.post_init()      def get_position_embeddings(self) -> nn.Em...

[View in documentation](modeling_distilbert.py_docs.md)

### `pre_classifier`

Occurrences: 4

Context: ...distilbert = DistilBertModel(config)         self.pre_classifier = nn.Linear(config.dim, config.dim)         self....

[View in documentation](modeling_distilbert.py_docs.md)

### `prediction_logits`

Occurrences: 10

Context: ... dlbrt_output[0]  # (bs, seq_length, dim)         prediction_logits = self.vocab_transform(hidden_states)  # (bs, seq...

[View in documentation](modeling_distilbert.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_distilbert.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import (     ...

[View in documentation](modeling_distilbert.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...el from ...processing_utils import Unpack from ...pytorch_utils import (     apply_chunking_to_forward, ) from .....

[View in documentation](modeling_distilbert.py_docs.md)

### `q_lin`

Occurrences: 2

Context: ...ivide self.dim: {self.dim} evenly")          self.q_lin = nn.Linear(in_features=config.dim, out_features=...

[View in documentation](modeling_distilbert.py_docs.md)

### `qa_dropout`

Occurrences: 1

Context: ...bels}")          self.dropout = nn.Dropout(config.qa_dropout)          # Initialize weights and apply final pr...

[View in documentation](modeling_distilbert.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...distilbert = DistilBertModel(config)         self.qa_outputs = nn.Linear(config.dim, config.num_labels)       ...

[View in documentation](modeling_distilbert.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...ention_head_size)          # get all proj         query_layer = self.q_lin(hidden_states).view(*hidden_shape).t...

[View in documentation](modeling_distilbert.py_docs.md)

### `register_buffer`

Occurrences: 1

Context: ...dropout = nn.Dropout(config.dropout)         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_distilbert.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ... in range(dim)] for pos in range(n_pos)])     out.requires_grad = False     out[:, 0::2] = torch.FloatTensor(np.s...

[View in documentation](modeling_distilbert.py_docs.md)

### `reshaped_logits`

Occurrences: 3

Context: ...(pooled_output)  # (bs * num_choices, 1)          reshaped_logits = logits.view(-1, num_choices)  # (bs, num_choice...

[View in documentation](modeling_distilbert.py_docs.md)

### `resize_position_embeddings`

Occurrences: 11

Context: ...turn self.embeddings.position_embeddings      def resize_position_embeddings(self, new_num_position_embeddings: int):         ...

[View in documentation](modeling_distilbert.py_docs.md)

### `return_dict`

Occurrences: 5

Context: ...           position_ids=position_ids,             return_dict=True,             **kwargs,         )         hid...

[View in documentation](modeling_distilbert.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...tokenizer([[prompt, choice0], [prompt, choice1]], return_tensors="pt", padding=True)         >>> outputs = model(*...

[View in documentation](modeling_distilbert.py_docs.md)

### `sa_layer_norm`

Occurrences: 2

Context: ...on = DistilBertSelfAttention(config)         self.sa_layer_norm = nn.LayerNorm(normalized_shape=config.dim, eps=1...

[View in documentation](modeling_distilbert.py_docs.md)

### `seq_classif_dropout`

Occurrences: 2

Context: ..._labels)         self.dropout = nn.Dropout(config.seq_classif_dropout)          # Initialize weights and apply final pr...

[View in documentation](modeling_distilbert.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...      hidden_state = distilbert_output[0]  # (bs, seq_len, dim)         pooled_output = hidden_state[:, 0] ...

[View in documentation](modeling_distilbert.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.lin1 = nn.Linear(in_features=con...

[View in documentation](modeling_distilbert.py_docs.md)

### `seq_length`

Occurrences: 8

Context: ...(input_ids)  # (bs, max_seq_length, dim)          seq_length = input_embeds.size(1)          if position_ids i...

[View in documentation](modeling_distilbert.py_docs.md)

### `sequence_length`

Occurrences: 4

Context: ...labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optional*):             Labels for computing ...

[View in documentation](modeling_distilbert.py_docs.md)

### `sequence_output`

Occurrences: 4

Context: ...ct=True,             **kwargs,         )          sequence_output = outputs[0]          sequence_output = self.drop...

[View in documentation](modeling_distilbert.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, new_embeddings: nn.Embedding):         self...

[View in documentation](modeling_distilbert.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...ule:         return self.vocab_projector      def set_output_embeddings(self, new_embeddings: nn.Module):         self.vo...

[View in documentation](modeling_distilbert.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_distilbert.py_docs.md)

### `sinusoidal_pos_embds`

Occurrences: 2

Context: ...if isinstance(module, Embeddings) and self.config.sinusoidal_pos_embds:             init.copy_(                 module.p...

[View in documentation](modeling_distilbert.py_docs.md)

### `start_logits`

Occurrences: 7

Context: ...(hidden_states)  # (bs, max_query_len, 2)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_distilbert.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_distilbert.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...ts_embeds: Optional[torch.Tensor] = None,         start_positions: Optional[torch.Tensor] = None,         end_posit...

[View in documentation](modeling_distilbert.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...rtConfig     base_model_prefix = "distilbert"     supports_gradient_checkpointing = True     _supports_flash_attn = True     _suppo...

[View in documentation](modeling_distilbert.py_docs.md)

### `torch`

Occurrences: 88

Context: ...import Optional, Union  import numpy as np import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_distilbert.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...umpy as np import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_distilbert.py_docs.md)

### `total_loss`

Occurrences: 3

Context: ...(-1).contiguous()  # (bs, max_query_len)          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_distilbert.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...h, dim)         return embeddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward...

[View in documentation](modeling_distilbert.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...h, dim)         return embeddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_distilbert.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t) """  from collections.abc import Callable from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_distilbert.py_docs.md)

### `v_lin`

Occurrences: 2

Context: ...config.dim, out_features=config.dim)         self.v_lin = nn.Linear(in_features=config.dim, out_features=...

[View in documentation](modeling_distilbert.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...ates).view(*hidden_shape).transpose(1, 2)         value_layer = self.v_lin(hidden_states).view(*hidden_shape).t...

[View in documentation](modeling_distilbert.py_docs.md)

### `vocab_layer_norm`

Occurrences: 2

Context: ... = nn.Linear(config.dim, config.dim)         self.vocab_layer_norm = nn.LayerNorm(config.dim, eps=1e-12)         sel...

[View in documentation](modeling_distilbert.py_docs.md)

### `vocab_projector`

Occurrences: 5

Context: ...lBertPreTrainedModel):     _tied_weights_keys = {"vocab_projector.weight": "distilbert.embeddings.word_embeddings.w...

[View in documentation](modeling_distilbert.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.dim, padding_idx=config.pad_token_id)    ...

[View in documentation](modeling_distilbert.py_docs.md)

### `vocab_transform`

Occurrences: 2

Context: ...distilbert = DistilBertModel(config)         self.vocab_transform = nn.Linear(config.dim, config.dim)         self....

[View in documentation](modeling_distilbert.py_docs.md)

### `word_embeddings`

Occurrences: 5

Context: ...dConfig):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.dim, pad...

[View in documentation](modeling_distilbert.py_docs.md)

