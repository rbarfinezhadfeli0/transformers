# Keywords: modeling_mpt.py

**File**: `src/transformers/models/mpt/modeling_mpt.py`
**Keywords extracted**: 159

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 5

Context: ...ds`.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_mpt.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, LayerNorm, MSELoss from torch....

[View in documentation](modeling_mpt.py_docs.md)

### `BaseModelOutputWithPastAndCrossAttentions`

Occurrences: 3

Context: ...intingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAttentions,     CausalLMOutputWithCrossAttentions,     Quest...

[View in documentation](modeling_mpt.py_docs.md)

### `Cache`

Occurrences: 7

Context: ...mport functional as F  from ...cache_utils import Cache, DynamicCache from ...generation import Generatio...

[View in documentation](modeling_mpt.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 4

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, LayerNorm, MSELoss from torch.nn import function...

[View in documentation](modeling_mpt.py_docs.md)

### `DynamicCache`

Occurrences: 2

Context: ...unctional as F  from ...cache_utils import Cache, DynamicCache from ...generation import GenerationMixin from .....

[View in documentation](modeling_mpt.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...r] = None,         attention_mask: Optional[torch.FloatTensor] = None,         inputs_embeds: Optional[torch.Fl...

[View in documentation](modeling_mpt.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...ort Cache, DynamicCache from ...generation import GenerationMixin from ...modeling_attn_mask_utils import _prepare_...

[View in documentation](modeling_mpt.py_docs.md)

### `GradientCheckpointingLayer`

Occurrences: 2

Context: ...sal_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_mpt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 HuggingFace Inc. team and MosaicML NLP team. # # Licensed und...

[View in documentation](modeling_mpt.py_docs.md)

### `LayerNorm`

Occurrences: 4

Context: ...ch.nn import BCEWithLogitsLoss, CrossEntropyLoss, LayerNorm, MSELoss from torch.nn import functional as F  fr...

[View in documentation](modeling_mpt.py_docs.md)

### `LongTensor`

Occurrences: 16

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         past_key_values: Optional[Cache]...

[View in documentation](modeling_mpt.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...    # Transformer blocks         self.blocks = nn.ModuleList([MptBlock(config, layer_idx=i) for i in range(con...

[View in documentation](modeling_mpt.py_docs.md)

### `MptAttention`

Occurrences: 2

Context: ...libi * slopes     return alibi.squeeze(0)   class MptAttention(nn.Module):     """Multi-head self attention.    ...

[View in documentation](modeling_mpt.py_docs.md)

### `MptBlock`

Occurrences: 3

Context: ... output + residual          return output   class MptBlock(GradientCheckpointingLayer):     def __init__(sel...

[View in documentation](modeling_mpt.py_docs.md)

### `MptConfig`

Occurrences: 9

Context: ...docstring, logging from .configuration_mpt import MptConfig   logger = logging.get_logger(__name__)   def bui...

[View in documentation](modeling_mpt.py_docs.md)

### `MptForCausalLM`

Occurrences: 2

Context: ...ied to the input     embeddings).     """ ) class MptForCausalLM(MptPreTrainedModel, GenerationMixin):     _tied_w...

[View in documentation](modeling_mpt.py_docs.md)

### `MptForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class MptForQuestionAnswering(MptPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_mpt.py_docs.md)

### `MptForSequenceClassification`

Occurrences: 3

Context: ...classification head on top (linear layer).      [`MptForSequenceClassification`] uses the last token in order to do the classifi...

[View in documentation](modeling_mpt.py_docs.md)

### `MptForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class MptForTokenClassification(MptPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_mpt.py_docs.md)

### `MptMLP`

Occurrences: 2

Context: ...         return attn_output, attn_weights   class MptMLP(nn.Module):     def __init__(self, config: MptCon...

[View in documentation](modeling_mpt.py_docs.md)

### `MptModel`

Occurrences: 6

Context: ...it_modules = ["MptBlock"]   @auto_docstring class MptModel(MptPreTrainedModel):     def __init__(self, confi...

[View in documentation](modeling_mpt.py_docs.md)

### `MptPreTrainedModel`

Occurrences: 7

Context: ...turn output, attn_weights   @auto_docstring class MptPreTrainedModel(PreTrainedModel):     config: MptConfig     base_...

[View in documentation](modeling_mpt.py_docs.md)

### `Optional`

Occurrences: 53

Context: ...rch MPT model."""  import math from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_mpt.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_docstring, logging from...

[View in documentation](modeling_mpt.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 10

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_mpt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch MPT model."""  import math from typing import Opt...

[View in documentation](modeling_mpt.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...tions,     CausalLMOutputWithCrossAttentions,     QuestionAnsweringModelOutput,     SequenceClassifierOutputWithPast,     TokenC...

[View in documentation](modeling_mpt.py_docs.md)

### `SequenceClassifierOutputWithPast`

Occurrences: 3

Context: ...Attentions,     QuestionAnsweringModelOutput,     SequenceClassifierOutputWithPast,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_mpt.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...Output,     SequenceClassifierOutputWithPast,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_mpt.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...(position_bias.shape) != 3:                 raise ValueError(f"Expecting position_bias shape to be 3 dimension...

[View in documentation](modeling_mpt.py_docs.md)

### `__init__`

Occurrences: 16

Context: ... user to also use additive bias.     """      def __init__(self, config: MptConfig, layer_idx: Optional[int]...

[View in documentation](modeling_mpt.py_docs.md)

### `_prepare_4d_causal_attention_mask`

Occurrences: 2

Context: ...tionMixin from ...modeling_attn_mask_utils import _prepare_4d_causal_attention_mask from ...modeling_layers import GradientCheckpoint...

[View in documentation](modeling_mpt.py_docs.md)

### `alibi_bias_max`

Occurrences: 4

Context: ...uild_mpt_alibi_tensor(num_heads, sequence_length, alibi_bias_max=8, device=None):     r"""     Link to paper: http...

[View in documentation](modeling_mpt.py_docs.md)

### `all_hidden_states`

Occurrences: 7

Context: ...tions = () if output_attentions else None         all_hidden_states = () if output_hidden_states else None          #...

[View in documentation](modeling_mpt.py_docs.md)

### `all_self_attentions`

Occurrences: 5

Context: ...)          hidden_states = inputs_embeds          all_self_attentions = () if output_attentions else None         all_h...

[View in documentation](modeling_mpt.py_docs.md)

### `attention_mask`

Occurrences: 25

Context: ... past_key_values: Optional[Cache] = None,         attention_mask: Optional[torch.Tensor] = None,         cache_pos...

[View in documentation](modeling_mpt.py_docs.md)

### `attention_scores`

Occurrences: 6

Context: ...ue_states, self.layer_idx, cache_kwargs)          attention_scores = torch.matmul(query_states, key_states.transpose...

[View in documentation](modeling_mpt.py_docs.md)

### `attn_config`

Occurrences: 5

Context: ... self.n_heads         self.softmax_scale = config.attn_config.softmax_scale         if self.softmax_scale is No...

[View in documentation](modeling_mpt.py_docs.md)

### `attn_dropout_p`

Occurrences: 2

Context: ...rt(self.hidden_size / self.n_heads)          self.attn_dropout_p = config.attn_config.attn_pdrop         self.clip...

[View in documentation](modeling_mpt.py_docs.md)

### `attn_output`

Occurrences: 2

Context: ...iguous().view(batch_size, seq_length, -1)         attn_output = self.out_proj(context_states)          return a...

[View in documentation](modeling_mpt.py_docs.md)

### `attn_outputs`

Occurrences: 2

Context: ... hidden_states          # Self attention.         attn_outputs, attn_weights = self.attn(             layernorm_...

[View in documentation](modeling_mpt.py_docs.md)

### `attn_pdrop`

Occurrences: 3

Context: ...         self.attn_dropout_p = config.attn_config.attn_pdrop         self.clip_qkv = config.attn_config.clip_q...

[View in documentation](modeling_mpt.py_docs.md)

### `attn_weights`

Occurrences: 7

Context: ...ch_size, n_heads, seq_length, key_length)         attn_weights = nn.functional.softmax(attention_scores.float(),...

[View in documentation](modeling_mpt.py_docs.md)

### `auto_docstring`

Occurrences: 12

Context: ...utils import PreTrainedModel from ...utils import auto_docstring, logging from .configuration_mpt import MptConfig...

[View in documentation](modeling_mpt.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...Model(PreTrainedModel):     config: MptConfig     base_model_prefix = "transformer"     supports_gradient_checkpointi...

[View in documentation](modeling_mpt.py_docs.md)

### `batch_size`

Occurrences: 26

Context: ...on: Optional[torch.Tensor] = None,     ):         batch_size, seq_length = hidden_states.shape[:2]          mi...

[View in documentation](modeling_mpt.py_docs.md)

### `build_alibi_tensor`

Occurrences: 1

Context: ... else None          # Compute alibi tensor: check build_alibi_tensor documentation         past_key_values_length = pa...

[View in documentation](modeling_mpt.py_docs.md)

### `build_mpt_alibi_tensor`

Occurrences: 4

Context: ...fig   logger = logging.get_logger(__name__)   def build_mpt_alibi_tensor(num_heads, sequence_length, alibi_bias_max=8, dev...

[View in documentation](modeling_mpt.py_docs.md)

### `cache_kwargs`

Occurrences: 2

Context: ...      if past_key_values is not None:             cache_kwargs = {"cache_position": cache_position}             ...

[View in documentation](modeling_mpt.py_docs.md)

### `cache_position`

Occurrences: 12

Context: ...tion_mask: Optional[torch.Tensor] = None,         cache_position: Optional[torch.Tensor] = None,     ):         ba...

[View in documentation](modeling_mpt.py_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...oss from torch.nn import functional as F  from ...cache_utils import Cache, DynamicCache from ...generation imp...

[View in documentation](modeling_mpt.py_docs.md)

### `causal_mask`

Occurrences: 4

Context: ...ax_seq_len, device=hidden_states.device)          causal_mask = _prepare_4d_causal_attention_mask(             ...

[View in documentation](modeling_mpt.py_docs.md)

### `classifier_dropout`

Occurrences: 7

Context: ...er = MptModel(config)         if hasattr(config, "classifier_dropout") and config.classifier_dropout is not None:     ...

[View in documentation](modeling_mpt.py_docs.md)

### `clip_qkv`

Occurrences: 5

Context: ...ut_p = config.attn_config.attn_pdrop         self.clip_qkv = config.attn_config.clip_qkv         self.Wqkv =...

[View in documentation](modeling_mpt.py_docs.md)

### `configuration_mpt`

Occurrences: 1

Context: ...rom ...utils import auto_docstring, logging from .configuration_mpt import MptConfig   logger = logging.get_logger(__...

[View in documentation](modeling_mpt.py_docs.md)

### `context_states`

Occurrences: 4

Context: ....attn_dropout_p, training=self.training)          context_states = torch.matmul(attn_weights, value_states)       ...

[View in documentation](modeling_mpt.py_docs.md)

### `custom_intro`

Occurrences: 2

Context: ...self_attentions,         )   @auto_docstring(     custom_intro="""     The MPT Model transformer with a language...

[View in documentation](modeling_mpt.py_docs.md)

### `deprecated_arguments`

Occurrences: 1

Context: ...    return_dict: Optional[bool] = None,         **deprecated_arguments,     ) -> Union[tuple[torch.Tensor], TokenClassif...

[View in documentation](modeling_mpt.py_docs.md)

### `down_proj`

Occurrences: 2

Context: ...lf.act = nn.GELU(approximate="none")         self.down_proj = nn.Linear(4 * hidden_size, hidden_size, bias=Fa...

[View in documentation](modeling_mpt.py_docs.md)

### `dropout_rate`

Occurrences: 2

Context: ...          self.ffn = MptMLP(config)          self.dropout_rate = config.attn_config.attn_pdrop         self.resi...

[View in documentation](modeling_mpt.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_mpt.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_mpt.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         outpu...

[View in documentation](modeling_mpt.py_docs.md)

### `forward`

Occurrences: 8

Context: ...alse)         self.layer_idx = layer_idx      def forward(         self,         hidden_states: torch.Tenso...

[View in documentation](modeling_mpt.py_docs.md)

### `functional`

Occurrences: 3

Context: ...ropyLoss, LayerNorm, MSELoss from torch.nn import functional as F  from ...cache_utils import Cache, DynamicCa...

[View in documentation](modeling_mpt.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_input_embeddings(self):         return self.wte      def build_mpt...

[View in documentation](modeling_mpt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...iguration_mpt import MptConfig   logger = logging.get_logger(__name__)   def build_mpt_alibi_tensor(num_heads,...

[View in documentation](modeling_mpt.py_docs.md)

### `get_seq_length`

Occurrences: 7

Context: ..._values is None else seq_length + past_key_values.get_seq_length()          if position_bias is not None:         ...

[View in documentation](modeling_mpt.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...Hub         self.norm_f.bias = None          self.gradient_checkpointing = False          # Initialize weights and apply f...

[View in documentation](modeling_mpt.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ....max_seq_length = config.max_seq_len         self.head_dim = self.hidden_size // self.n_heads         self.s...

[View in documentation](modeling_mpt.py_docs.md)

### `hidden_dropout`

Occurrences: 5

Context: ...idden_size, hidden_size, bias=False)         self.hidden_dropout = config.attn_config.attn_pdrop      def forward(...

[View in documentation](modeling_mpt.py_docs.md)

### `hidden_size`

Occurrences: 27

Context: ... = None):         super().__init__()         self.hidden_size = config.hidden_size         self.n_heads = confi...

[View in documentation](modeling_mpt.py_docs.md)

### `hidden_states`

Occurrences: 43

Context: ...layer_idx      def forward(         self,         hidden_states: torch.Tensor,         position_bias: torch.Tenso...

[View in documentation](modeling_mpt.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_mpt.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_mpt.py_docs.md)

### `input_ids`

Occurrences: 37

Context: ..._docstring     def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         past_...

[View in documentation](modeling_mpt.py_docs.md)

### `input_ids_length`

Occurrences: 10

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, input_ids_length)`):             `input_ids_length` = `sequence_le...

[View in documentation](modeling_mpt.py_docs.md)

### `inputs_embeds`

Occurrences: 26

Context: ...tion_mask: Optional[torch.Tensor] = None,         inputs_embeds: Optional[torch.LongTensor] = None,         use_c...

[View in documentation](modeling_mpt.py_docs.md)

### `intermediate_output`

Occurrences: 2

Context: ... = self.act(self.up_proj(hidden_states))          intermediate_output = self.down_proj(hidden_states)          output =...

[View in documentation](modeling_mpt.py_docs.md)

### `key_length`

Occurrences: 3

Context: ...ons, got {len(position_bias.shape)}")             key_length = key_states.shape[-2]              position_bias...

[View in documentation](modeling_mpt.py_docs.md)

### `key_states`

Occurrences: 7

Context: ...ip_qkv, max=self.clip_qkv)          query_states, key_states, value_states = mixed_qkv.chunk(3, dim=2)        ...

[View in documentation](modeling_mpt.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...odelOutputWithPastAndCrossAttentions(             last_hidden_state=hidden_states,             past_key_values=past_k...

[View in documentation](modeling_mpt.py_docs.md)

### `last_non_pad_token`

Occurrences: 4

Context: ... if self.config.pad_token_id is None:             last_non_pad_token = -1         elif input_ids is not None:         ...

[View in documentation](modeling_mpt.py_docs.md)

### `layer_idx`

Occurrences: 7

Context: ...   """      def __init__(self, config: MptConfig, layer_idx: Optional[int] = None):         super().__init__(...

[View in documentation](modeling_mpt.py_docs.md)

### `layer_norm_epsilon`

Occurrences: 3

Context: ...  self.norm_1 = LayerNorm(hidden_size, eps=config.layer_norm_epsilon)         # backward compatibility with weights on...

[View in documentation](modeling_mpt.py_docs.md)

### `layer_past`

Occurrences: 3

Context: ...or,         attention_mask: torch.Tensor,         layer_past: Optional[Cache] = None,         use_cache: bool ...

[View in documentation](modeling_mpt.py_docs.md)

### `layernorm_output`

Occurrences: 4

Context: ...t the beginning of the transformer layer.         layernorm_output = self.norm_1(hidden_states)          residual = ...

[View in documentation](modeling_mpt.py_docs.md)

### `lm_head`

Occurrences: 4

Context: ...del, GenerationMixin):     _tied_weights_keys = {"lm_head.weight": "transformer.wte.weight"}      def __ini...

[View in documentation](modeling_mpt.py_docs.md)

### `logits_to_keep`

Occurrences: 4

Context: ..._position: Optional[torch.Tensor] = None,         logits_to_keep: Union[int, torch.Tensor] = 0,         **kwargs, ...

[View in documentation](modeling_mpt.py_docs.md)

### `loss_fct`

Occurrences: 12

Context: ...fig.problem_type == "regression":                 loss_fct = MSELoss()                 if self.num_labels ==...

[View in documentation](modeling_mpt.py_docs.md)

### `loss_function`

Occurrences: 1

Context: ...   if labels is not None:             loss = self.loss_function(logits=logits, labels=labels, vocab_size=self.con...

[View in documentation](modeling_mpt.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...:             attention_scores = attention_scores.masked_fill(attention_mask, torch.finfo(query_states.dtype).m...

[View in documentation](modeling_mpt.py_docs.md)

### `math`

Occurrences: 4

Context: ...der the License. """PyTorch MPT model."""  import math from typing import Optional, Union  import torch ...

[View in documentation](modeling_mpt.py_docs.md)

### `max_seq_len`

Occurrences: 2

Context: ...nfig.n_heads         self.max_seq_length = config.max_seq_len         self.head_dim = self.hidden_size // self....

[View in documentation](modeling_mpt.py_docs.md)

### `max_seq_length`

Occurrences: 1

Context: ...       self.n_heads = config.n_heads         self.max_seq_length = config.max_seq_len         self.head_dim = self...

[View in documentation](modeling_mpt.py_docs.md)

### `mixed_qkv`

Occurrences: 4

Context: ...ze, seq_length = hidden_states.shape[:2]          mixed_qkv = self.Wqkv(hidden_states)         if self.clip_q...

[View in documentation](modeling_mpt.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...from ...generation import GenerationMixin from ...modeling_attn_mask_utils import _prepare_4d_causal_attention_mask from ......

[View in documentation](modeling_mpt.py_docs.md)

### `modeling_layers`

Occurrences: 1

Context: ... import _prepare_4d_causal_attention_mask from ...modeling_layers import GradientCheckpointingLayer from ...modelin...

[View in documentation](modeling_mpt.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ..._layers import GradientCheckpointingLayer from ...modeling_outputs import (     BaseModelOutputWithPastAndCrossAtten...

[View in documentation](modeling_mpt.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...putWithPast,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import auto_...

[View in documentation](modeling_mpt.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_mpt.py_docs.md)

### `n_heads`

Occurrences: 10

Context: ...elf.hidden_size = config.hidden_size         self.n_heads = config.n_heads         self.max_seq_length = co...

[View in documentation](modeling_mpt.py_docs.md)

### `n_layers`

Occurrences: 1

Context: ...tBlock(config, layer_idx=i) for i in range(config.n_layers)])          # Final Layer Norm         self.norm_...

[View in documentation](modeling_mpt.py_docs.md)

### `new_embeddings`

Occurrences: 6

Context: ..._max, device)      def set_input_embeddings(self, new_embeddings: torch.Tensor):         self.wte = new_embeddings...

[View in documentation](modeling_mpt.py_docs.md)

### `non_pad_mask`

Occurrences: 2

Context: ...ken that is not equal to pad_token_id             non_pad_mask = (input_ids != self.config.pad_token_id).to(logi...

[View in documentation](modeling_mpt.py_docs.md)

### `norm_f`

Occurrences: 3

Context: ...ayers)])          # Final Layer Norm         self.norm_f = LayerNorm(self.hidden_size, eps=config.layer_no...

[View in documentation](modeling_mpt.py_docs.md)

### `num_heads`

Occurrences: 9

Context: ...get_logger(__name__)   def build_mpt_alibi_tensor(num_heads, sequence_length, alibi_bias_max=8, device=None):...

[View in documentation](modeling_mpt.py_docs.md)

### `num_labels`

Occurrences: 16

Context: ...g):         super().__init__(config)         self.num_labels = config.num_labels         self.transformer = Mp...

[View in documentation](modeling_mpt.py_docs.md)

### `out_proj`

Occurrences: 2

Context: ...e, 3 * self.hidden_size, bias=False)         self.out_proj = nn.Linear(self.hidden_size, self.hidden_size, b...

[View in documentation](modeling_mpt.py_docs.md)

### `output_attentions`

Occurrences: 22

Context: ... = None,         use_cache: bool = False,         output_attentions: bool = False,         cache_position: Optional[t...

[View in documentation](modeling_mpt.py_docs.md)

### `output_hidden_states`

Occurrences: 20

Context: ...output_attentions: Optional[bool] = None,         output_hidden_states: Optional[bool] = None,         return_dict: Opti...

[View in documentation](modeling_mpt.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...to know the position of the last token. If a     `pad_token_id` is defined in the configuration, it finds the la...

[View in documentation](modeling_mpt.py_docs.md)

### `past_key_values`

Occurrences: 43

Context: ...sor,         position_bias: torch.Tensor,         past_key_values: Optional[Cache] = None,         attention_mask: ...

[View in documentation](modeling_mpt.py_docs.md)

### `past_key_values_length`

Occurrences: 3

Context: ...r: check build_alibi_tensor documentation         past_key_values_length = past_key_values.get_seq_length() if past_key_va...

[View in documentation](modeling_mpt.py_docs.md)

### `pooled_logits`

Occurrences: 7

Context: ...ion with `inputs_embeds.`"             )          pooled_logits = logits[torch.arange(batch_size, device=logits.d...

[View in documentation](modeling_mpt.py_docs.md)

### `position_bias`

Occurrences: 14

Context: ...elf,         hidden_states: torch.Tensor,         position_bias: torch.Tensor,         past_key_values: Optional[...

[View in documentation](modeling_mpt.py_docs.md)

### `position_bias_key_index`

Occurrences: 2

Context: ...position_bias.size(1) - query_length)             position_bias_key_index = max(0, position_bias.size(2) - key_length)     ...

[View in documentation](modeling_mpt.py_docs.md)

### `position_bias_query_index`

Occurrences: 2

Context: ...   key_length = key_states.shape[-2]              position_bias_query_index = max(0, position_bias.size(1) - query_length)   ...

[View in documentation](modeling_mpt.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self):         re...

[View in documentation](modeling_mpt.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_mpt.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ... self.transformer = MptModel(config)         self.qa_outputs = nn.Linear(config.hidden_size, 2)          # Ini...

[View in documentation](modeling_mpt.py_docs.md)

### `query_length`

Occurrences: 2

Context: ...s.transpose(-1, -2)) * self.softmax_scale         query_length = seq_length if past_key_values is None else seq_...

[View in documentation](modeling_mpt.py_docs.md)

### `query_states`

Occurrences: 5

Context: ...p(min=-self.clip_qkv, max=self.clip_qkv)          query_states, key_states, value_states = mixed_qkv.chunk(3, di...

[View in documentation](modeling_mpt.py_docs.md)

### `resid_attn_dropout`

Occurrences: 2

Context: ...rate = config.attn_config.attn_pdrop         self.resid_attn_dropout = nn.Dropout(self.dropout_rate)      def forward(...

[View in documentation](modeling_mpt.py_docs.md)

### `return_dict`

Occurrences: 33

Context: ...put_hidden_states: Optional[bool] = None,         return_dict: Optional[bool] = None,         cache_position: O...

[View in documentation](modeling_mpt.py_docs.md)

### `seq_length`

Occurrences: 16

Context: ...[torch.Tensor] = None,     ):         batch_size, seq_length = hidden_states.shape[:2]          mixed_qkv = se...

[View in documentation](modeling_mpt.py_docs.md)

### `seq_length_with_past`

Occurrences: 2

Context: ...h() if past_key_values is not None else 0         seq_length_with_past = seq_length + past_key_values_length         if ...

[View in documentation](modeling_mpt.py_docs.md)

### `sequence_length`

Occurrences: 16

Context: ...__name__)   def build_mpt_alibi_tensor(num_heads, sequence_length, alibi_bias_max=8, device=None):     r"""     Lin...

[View in documentation](modeling_mpt.py_docs.md)

### `sequence_output`

Occurrences: 2

Context: ...      return_dict=return_dict,         )          sequence_output = outputs[0]          logits = self.qa_outputs(se...

[View in documentation](modeling_mpt.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...sequence_length, alibi_bias_max, device)      def set_input_embeddings(self, new_embeddings: torch.Tensor):         self...

[View in documentation](modeling_mpt.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def set_output_embeddings(self, new_embeddings: torch.Tensor):         self...

[View in documentation](modeling_mpt.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_mpt.py_docs.md)

### `slice_indices`

Occurrences: 2

Context: ...to float if we are not computing the loss         slice_indices = slice(-logits_to_keep, None) if isinstance(logi...

[View in documentation](modeling_mpt.py_docs.md)

### `softmax_scale`

Occurrences: 5

Context: ...m = self.hidden_size // self.n_heads         self.softmax_scale = config.attn_config.softmax_scale         if sel...

[View in documentation](modeling_mpt.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...logits = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_mpt.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_mpt.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_mpt.py_docs.md)

### `supports_gradient_checkpointing`

Occurrences: 1

Context: ...tConfig     base_model_prefix = "transformer"     supports_gradient_checkpointing = True     _no_split_modules = ["MptBlock"]   @au...

[View in documentation](modeling_mpt.py_docs.md)

### `token_indices`

Occurrences: 2

Context: ...en_id).to(logits.device, torch.int32)             token_indices = torch.arange(input_ids.shape[-1], device=logits...

[View in documentation](modeling_mpt.py_docs.md)

### `torch`

Occurrences: 70

Context: ...t math from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_mpt.py_docs.md)

### `torch.nn`

Occurrences: 2

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, Layer...

[View in documentation](modeling_mpt.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_mpt.py_docs.md)

### `transformer_outputs`

Occurrences: 17

Context: ...ot None else self.config.use_return_dict          transformer_outputs = self.transformer(             input_ids,       ...

[View in documentation](modeling_mpt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...cense. """PyTorch MPT model."""  import math from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_mpt.py_docs.md)

### `up_proj`

Occurrences: 2

Context: ...   hidden_size = config.hidden_size          self.up_proj = nn.Linear(hidden_size, 4 * hidden_size, bias=Fa...

[View in documentation](modeling_mpt.py_docs.md)

### `use_cache`

Occurrences: 22

Context: ...      layer_past: Optional[Cache] = None,         use_cache: bool = False,         output_attentions: bool = ...

[View in documentation](modeling_mpt.py_docs.md)

### `use_return_dict`

Occurrences: 5

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_mpt.py_docs.md)

### `value_states`

Occurrences: 7

Context: ...self.clip_qkv)          query_states, key_states, value_states = mixed_qkv.chunk(3, dim=2)         query_states ...

[View in documentation](modeling_mpt.py_docs.md)

### `vocab_size`

Occurrences: 6

Context: ... Embedding         self.wte = nn.Embedding(config.vocab_size, self.hidden_size)          # Transformer blocks ...

[View in documentation](modeling_mpt.py_docs.md)

### `warning_once`

Occurrences: 2

Context: ...             if use_cache:                 logger.warning_once(                     "`use_cache=True` is incompa...

[View in documentation](modeling_mpt.py_docs.md)

