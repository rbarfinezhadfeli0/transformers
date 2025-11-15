# Keywords: modeling_albert.py

**File**: `src/transformers/models/albert/modeling_albert.py`
**Keywords extracted**: 194

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...masking_utils import create_bidirectional...

[View in documentation](modeling_albert.py_docs.md)

### `ALL_ATTENTION_FUNCTIONS`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import ...

[View in documentation](modeling_albert.py_docs.md)

### `AlbertAttention`

Occurrences: 3

Context: ...s()      return attn_output, attn_weights   class AlbertAttention(nn.Module):     def __init__(self, config: Albert...

[View in documentation](modeling_albert.py_docs.md)

### `AlbertConfig`

Occurrences: 16

Context: ...ck_model_inputs from .configuration_albert import AlbertConfig   logger = logging.get_logger(__name__)   class A...

[View in documentation](modeling_albert.py_docs.md)

### `AlbertEmbeddings`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class AlbertEmbeddings(nn.Module):     """     Construct the embeddings ...

[View in documentation](modeling_albert.py_docs.md)

### `AlbertForMaskedLM`

Occurrences: 4

Context: ...ut)         return logits   @auto_docstring class AlbertForMaskedLM(AlbertPreTrainedModel):     _tied_weights_keys = ...

[View in documentation](modeling_albert.py_docs.md)

### `AlbertForMultipleChoice`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class AlbertForMultipleChoice(AlbertPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_albert.py_docs.md)

### `AlbertForPreTraining`

Occurrences: 5

Context: ...string(     custom_intro="""     Output type of [`AlbertForPreTraining`].     """ ) class AlbertForPreTrainingOutput(Mod...

[View in documentation](modeling_albert.py_docs.md)

### `AlbertForPreTrainingOutput`

Occurrences: 5

Context: ...type of [`AlbertForPreTraining`].     """ ) class AlbertForPreTrainingOutput(ModelOutput):     r"""     loss (*optional*, retu...

[View in documentation](modeling_albert.py_docs.md)

### `AlbertForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class AlbertForQuestionAnswering(AlbertPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_albert.py_docs.md)

### `AlbertForSequenceClassification`

Occurrences: 2

Context: ...     output) e.g. for GLUE tasks.     """ ) class AlbertForSequenceClassification(AlbertPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_albert.py_docs.md)

### `AlbertForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class AlbertForTokenClassification(AlbertPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_albert.py_docs.md)

### `AlbertLayer`

Occurrences: 3

Context: ...         return attn_output, attn_weights   class AlbertLayer(nn.Module):     def __init__(self, config: Albert...

[View in documentation](modeling_albert.py_docs.md)

### `AlbertLayerGroup`

Occurrences: 2

Context: ...put(ffn_output)         return ffn_output   class AlbertLayerGroup(nn.Module):     def __init__(self, config: Albert...

[View in documentation](modeling_albert.py_docs.md)

### `AlbertMLMHead`

Occurrences: 4

Context: ...s_(module.weight)         elif isinstance(module, AlbertMLMHead):             init.zeros_(module.bias)   @datacla...

[View in documentation](modeling_albert.py_docs.md)

### `AlbertModel`

Occurrences: 8

Context: ...orch.FloatTensor]] = None   @auto_docstring class AlbertModel(AlbertPreTrainedModel):     config_class = Albert...

[View in documentation](modeling_albert.py_docs.md)

### `AlbertPreTrainedModel`

Occurrences: 9

Context: ...dden_state=hidden_states)   @auto_docstring class AlbertPreTrainedModel(PreTrainedModel):     config_class = AlbertConfig...

[View in documentation](modeling_albert.py_docs.md)

### `AlbertSOPHead`

Occurrences: 2

Context: ...bertMLMHead(config)         self.sop_classifier = AlbertSOPHead(config)          # Initialize weights and apply f...

[View in documentation](modeling_albert.py_docs.md)

### `AlbertTransformer`

Occurrences: 2

Context: ...k, **kwargs)         return hidden_states   class AlbertTransformer(nn.Module):     def __init__(self, config: Albert...

[View in documentation](modeling_albert.py_docs.md)

### `AutoTokenizer`

Occurrences: 5

Context: ...   ```python         >>> from transformers import AutoTokenizer, AlbertForPreTraining         >>> import torch   ...

[View in documentation](modeling_albert.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_albert.py_docs.md)

### `BaseModelOutput`

Occurrences: 3

Context: ...tional_mask from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     MaskedLMOutp...

[View in documentation](modeling_albert.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 3

Context: ...odeling_outputs import (     BaseModelOutput,     BaseModelOutputWithPooling,     MaskedLMOutput,     MultipleChoiceModelOutpu...

[View in documentation](modeling_albert.py_docs.md)

### `Callable`

Occurrences: 2

Context: ...rch ALBERT model."""  from collections.abc import Callable from dataclasses import dataclass from typing imp...

[View in documentation](modeling_albert.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 7

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_albert.py_docs.md)

### `FloatTensor`

Occurrences: 28

Context: ...or] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,     ) -> torch.Tensor:         if input_...

[View in documentation](modeling_albert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... # Copyright 2018 Google AI, Google Brain and the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_albert.py_docs.md)

### `LayerNorm`

Occurrences: 11

Context: ..._vocab_size, config.embedding_size)          self.LayerNorm = nn.LayerNorm(config.embedding_size, eps=config....

[View in documentation](modeling_albert.py_docs.md)

### `LongTensor`

Occurrences: 41

Context: ...(         self,         input_ids: Optional[torch.LongTensor] = None,         token_type_ids: Optional[torch.L...

[View in documentation](modeling_albert.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...apply_chunking_to_forward, ) from ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging from...

[View in documentation](modeling_albert.py_docs.md)

### `ModuleList`

Occurrences: 2

Context: ...per().__init__()          self.albert_layers = nn.ModuleList([AlbertLayer(config) for _ in range(config.inner_...

[View in documentation](modeling_albert.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 2

Context: ...seModelOutputWithPooling,     MaskedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_albert.py_docs.md)

### `Optional`

Occurrences: 59

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import nn from to...

[View in documentation](modeling_albert.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ......modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...py...

[View in documentation](modeling_albert.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.__call__`] and             [`PreTrainedTokenizer....

[View in documentation](modeling_albert.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch ALBERT model."""  from collections.abc import Cal...

[View in documentation](modeling_albert.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 2

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_albert.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_albert.py_docs.md)

### `SoftMax`

Occurrences: 2

Context: ...ing head (scores for each vocabulary token before SoftMax).     sop_logits (`torch.FloatTensor` of shape `(...

[View in documentation](modeling_albert.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FU...

[View in documentation](modeling_albert.py_docs.md)

### `TransformersKwargs`

Occurrences: 13

Context: ...g_to_forward, ) from ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging from ...utils.generic im...

[View in documentation](modeling_albert.py_docs.md)

### `Unpack`

Occurrences: 13

Context: ..., PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import (     apply_chunking...

[View in documentation](modeling_albert.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...attr(config, "embedding_size"):             raise ValueError(                 f"The hidden size ({config.hidde...

[View in documentation](modeling_albert.py_docs.md)

### `__init__`

Occurrences: 28

Context: ...ition and token_type embeddings.     """      def __init__(self, config: AlbertConfig):         super().__in...

[View in documentation](modeling_albert.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...ertAttention,     }      @torch.no_grad()     def _init_weights(self, module):         """Initialize the weights....

[View in documentation](modeling_albert.py_docs.md)

### `add_pooling_layer`

Occurrences: 6

Context: ...rt"      def __init__(self, config: AlbertConfig, add_pooling_layer: bool = True):         r"""         add_pooling_l...

[View in documentation](modeling_albert.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ....tensor(tokenizer.encode("Hello, my dog is cute", add_special_tokens=True)).unsqueeze(0)         >>> # Batch size 1   ...

[View in documentation](modeling_albert.py_docs.md)

### `albert_layer`

Occurrences: 2

Context: ...le[torch.Tensor]], ...]:         for layer_index, albert_layer in enumerate(self.albert_layers):             hid...

[View in documentation](modeling_albert.py_docs.md)

### `albert_layer_groups`

Occurrences: 2

Context: ....embedding_size, config.hidden_size)         self.albert_layer_groups = nn.ModuleList([AlbertLayerGroup(config) for _ i...

[View in documentation](modeling_albert.py_docs.md)

### `albert_layers`

Occurrences: 2

Context: ...Config):         super().__init__()          self.albert_layers = nn.ModuleList([AlbertLayer(config) for _ in ran...

[View in documentation](modeling_albert.py_docs.md)

### `all_head_size`

Occurrences: 4

Context: ...n_size // config.num_attention_heads         self.all_head_size = self.num_attention_heads * self.attention_head_...

[View in documentation](modeling_albert.py_docs.md)

### `apply_chunking_to_forward`

Occurrences: 2

Context: ... import Unpack from ...pytorch_utils import (     apply_chunking_to_forward, ) from ...utils import ModelOutput, Transformers...

[View in documentation](modeling_albert.py_docs.md)

### `as_tuple`

Occurrences: 1

Context: ....input_ids == tokenizer.mask_token_id)[0].nonzero(as_tuple=True)[0]         >>> predicted_token_id = logits[...

[View in documentation](modeling_albert.py_docs.md)

### `attention_dropout`

Occurrences: 2

Context: ...ng = self.attention_head_size**-0.5          self.attention_dropout = nn.Dropout(config.attention_probs_dropout_prob)...

[View in documentation](modeling_albert.py_docs.md)

### `attention_head_size`

Occurrences: 4

Context: ...elf.hidden_size = config.hidden_size         self.attention_head_size = config.hidden_size // config.num_attention_head...

[View in documentation](modeling_albert.py_docs.md)

### `attention_interface`

Occurrences: 3

Context: ...tes).view(*hidden_shape).transpose(1, 2)          attention_interface: Callable = eager_attention_forward         if se...

[View in documentation](modeling_albert.py_docs.md)

### `attention_mask`

Occurrences: 40

Context: ...  key: torch.Tensor,     value: torch.Tensor,     attention_mask: Optional[torch.Tensor],     scaling: Optional[fl...

[View in documentation](modeling_albert.py_docs.md)

### `attention_output`

Occurrences: 5

Context: ...  ) -> tuple[torch.Tensor, torch.Tensor]:         attention_output, _ = self.attention(hidden_states, attention_mask...

[View in documentation](modeling_albert.py_docs.md)

### `attention_probs_dropout_prob`

Occurrences: 1

Context: ...       self.attention_dropout = nn.Dropout(config.attention_probs_dropout_prob)         self.output_dropout = nn.Dropout(config....

[View in documentation](modeling_albert.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...      self.pooler_activation = None          self.attn_implementation = config._attn_implementation          # Initiali...

[View in documentation](modeling_albert.py_docs.md)

### `attn_output`

Occurrences: 14

Context: ...eights, p=dropout, training=module.training)      attn_output = torch.matmul(attn_weights, value)     attn_outp...

[View in documentation](modeling_albert.py_docs.md)

### `attn_weights`

Occurrences: 11

Context: ...y" and "key" to get the raw attention scores.     attn_weights = torch.matmul(query, key.transpose(2, 3)) * scal...

[View in documentation](modeling_albert.py_docs.md)

### `auto_docstring`

Occurrences: 17

Context: ... ...utils import ModelOutput, TransformersKwargs, auto_docstring, logging from ...utils.generic import can_return_...

[View in documentation](modeling_albert.py_docs.md)

### `base_model_prefix`

Occurrences: 2

Context: ...rainedModel):     config_class = AlbertConfig     base_model_prefix = "albert"     _supports_flash_attn = True     _s...

[View in documentation](modeling_albert.py_docs.md)

### `batch_size`

Occurrences: 14

Context: ... input_shape = inputs_embeds.size()[:-1]          batch_size, seq_length = input_shape          if position_id...

[View in documentation](modeling_albert.py_docs.md)

### `buffered_token_type_ids`

Occurrences: 4

Context: ...== effective bsz (input_shape[0])                 buffered_token_type_ids = self.token_type_ids.expand(position_ids.shape[0...

[View in documentation](modeling_albert.py_docs.md)

### `can_return_tuple`

Occurrences: 7

Context: ...o_docstring, logging from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_albert im...

[View in documentation](modeling_albert.py_docs.md)

### `check_model_inputs`

Occurrences: 2

Context: ...ng from ...utils.generic import can_return_tuple, check_model_inputs from .configuration_albert import AlbertConfig   ...

[View in documentation](modeling_albert.py_docs.md)

### `chunk_size_feed_forward`

Occurrences: 3

Context: ...it__()          self.config = config         self.chunk_size_feed_forward = config.chunk_size_feed_forward         self.seq...

[View in documentation](modeling_albert.py_docs.md)

### `classifier_dropout_prob`

Occurrences: 7

Context: ...nit__()          self.dropout = nn.Dropout(config.classifier_dropout_prob)         self.classifier = nn.Linear(config.hidde...

[View in documentation](modeling_albert.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...er the License. """PyTorch ALBERT model."""  from collections.abc import Callable from dataclasses import dataclass...

[View in documentation](modeling_albert.py_docs.md)

### `config_class`

Occurrences: 2

Context: ...class AlbertPreTrainedModel(PreTrainedModel):     config_class = AlbertConfig     base_model_prefix = "albert"  ...

[View in documentation](modeling_albert.py_docs.md)

### `configuration_albert`

Occurrences: 1

Context: ...import can_return_tuple, check_model_inputs from .configuration_albert import AlbertConfig   logger = logging.get_logger...

[View in documentation](modeling_albert.py_docs.md)

### `create_bidirectional_mask`

Occurrences: 2

Context: ...ations import ACT2FN from ...masking_utils import create_bidirectional_mask from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_albert.py_docs.md)

### `custom_intro`

Occurrences: 3

Context: ...s_(module.bias)   @dataclass @auto_docstring(     custom_intro="""     Output type of [`AlbertForPreTraining`]. ...

[View in documentation](modeling_albert.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...tions.abc import Callable from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_albert.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...el."""  from collections.abc import Callable from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_albert.py_docs.md)

### `dropout_pooled_output`

Occurrences: 2

Context: ...ed_output: torch.Tensor) -> torch.Tensor:         dropout_pooled_output = self.dropout(pooled_output)         logits = se...

[View in documentation](modeling_albert.py_docs.md)

### `eager_attention_forward`

Occurrences: 3

Context: ...opied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_albert.py_docs.md)

### `embedding_hidden_mapping_in`

Occurrences: 2

Context: ...it__()          self.config = config         self.embedding_hidden_mapping_in = nn.Linear(config.embedding_size, config.hidden_...

[View in documentation](modeling_albert.py_docs.md)

### `embedding_output`

Occurrences: 3

Context: ...ctly one of input_ids or inputs_embeds")          embedding_output = self.embeddings(             input_ids, positio...

[View in documentation](modeling_albert.py_docs.md)

### `embedding_size`

Occurrences: 9

Context: ...beddings = nn.Embedding(config.vocab_size, config.embedding_size, padding_idx=config.pad_token_id)         self.po...

[View in documentation](modeling_albert.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ...attention_mask=attention_mask,         )          encoder_outputs = self.encoder(             embedding_output,    ...

[View in documentation](modeling_albert.py_docs.md)

### `end_logits`

Occurrences: 6

Context: ...qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_albert.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_albert.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...tions: Optional[torch.LongTensor] = None,         end_positions: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_albert.py_docs.md)

### `ff_chunk`

Occurrences: 2

Context: ...put = apply_chunking_to_forward(             self.ff_chunk,             self.chunk_size_feed_forward,       ...

[View in documentation](modeling_albert.py_docs.md)

### `ffn_output`

Occurrences: 10

Context: ...dden_size, config.intermediate_size)         self.ffn_output = nn.Linear(config.intermediate_size, config.hidd...

[View in documentation](modeling_albert.py_docs.md)

### `forward`

Occurrences: 14

Context: ...=torch.long), persistent=False         )      def forward(         self,         input_ids: Optional[torch....

[View in documentation](modeling_albert.py_docs.md)

### `from`

Occurrences: 19

Context: ...s under the License. """PyTorch ALBERT model."""  from collections.abc import Callable from dataclasses ...

[View in documentation](modeling_albert.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("albert/albert-base-v2")         >>> model = Albe...

[View in documentation](modeling_albert.py_docs.md)

### `full_layer_layer_norm`

Occurrences: 2

Context: ...forward         self.seq_len_dim = 1         self.full_layer_layer_norm = nn.LayerNorm(config.hidden_size, eps=config.lay...

[View in documentation](modeling_albert.py_docs.md)

### `get_input_embeddings`

Occurrences: 3

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> nn.Embedding:         return self.embedd...

[View in documentation](modeling_albert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion_albert import AlbertConfig   logger = logging.get_logger(__name__)   class AlbertEmbeddings(nn.Module):   ...

[View in documentation](modeling_albert.py_docs.md)

### `get_output_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_output_embeddings(self) -> nn.Linear:         return self.predictio...

[View in documentation](modeling_albert.py_docs.md)

### `group_idx`

Occurrences: 2

Context: ...          # Index of the hidden group             group_idx = int(i / (self.config.num_hidden_layers / self.c...

[View in documentation](modeling_albert.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...den_size)         self.activation = ACT2FN[config.hidden_act]         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_albert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 4

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is...

[View in documentation](modeling_albert.py_docs.md)

### `hidden_shape`

Occurrences: 4

Context: ...   input_shape = hidden_states.shape[:-1]         hidden_shape = (*input_shape, -1, self.attention_head_size)   ...

[View in documentation](modeling_albert.py_docs.md)

### `hidden_size`

Occurrences: 24

Context: ...ig):         super().__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr...

[View in documentation](modeling_albert.py_docs.md)

### `hidden_states`

Occurrences: 44

Context: ...l = False      def forward(         self,         hidden_states: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_albert.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_albert.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_albert.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_albert.py_docs.md)

### `initializer_range`

Occurrences: 2

Context: ....normal_(module.weight, mean=0.0, std=self.config.initializer_range)             if module.bias is not None:         ...

[View in documentation](modeling_albert.py_docs.md)

### `inner_group_num`

Occurrences: 1

Context: ...leList([AlbertLayer(config) for _ in range(config.inner_group_num)])      def forward(         self,         hidden...

[View in documentation](modeling_albert.py_docs.md)

### `input_embeds`

Occurrences: 1

Context: ...mask(             config=self.config,             input_embeds=embedding_output,             attention_mask=atte...

[View in documentation](modeling_albert.py_docs.md)

### `input_ids`

Occurrences: 41

Context: ...        )      def forward(         self,         input_ids: Optional[torch.LongTensor] = None,         token...

[View in documentation](modeling_albert.py_docs.md)

### `input_shape`

Occurrences: 8

Context: ...or:         if input_ids is not None:             input_shape = input_ids.size()         else:             inpu...

[View in documentation](modeling_albert.py_docs.md)

### `inputs_embeds`

Occurrences: 35

Context: ...n_ids: Optional[torch.LongTensor] = None,         inputs_embeds: Optional[torch.FloatTensor] = None,     ) -> tor...

[View in documentation](modeling_albert.py_docs.md)

### `intermediate_size`

Occurrences: 2

Context: ...  self.ffn = nn.Linear(config.hidden_size, config.intermediate_size)         self.ffn_output = nn.Linear(config.inter...

[View in documentation](modeling_albert.py_docs.md)

### `is_causal`

Occurrences: 1

Context: ...en_size, eps=config.layer_norm_eps)          self.is_causal = False      def forward(         self,         h...

[View in documentation](modeling_albert.py_docs.md)

### `key_layer`

Occurrences: 2

Context: ...ates).view(*hidden_shape).transpose(1, 2)         key_layer = self.key(hidden_states).view(*hidden_shape).tra...

[View in documentation](modeling_albert.py_docs.md)

### `last_hidden_state`

Occurrences: 2

Context: ...gs,             )          return BaseModelOutput(last_hidden_state=hidden_states)   @auto_docstring class AlbertPreT...

[View in documentation](modeling_albert.py_docs.md)

### `layer_index`

Occurrences: 1

Context: ...h.Tensor, tuple[torch.Tensor]], ...]:         for layer_index, albert_layer in enumerate(self.albert_layers):  ...

[View in documentation](modeling_albert.py_docs.md)

### `layer_norm_eps`

Occurrences: 4

Context: ... = nn.LayerNorm(config.embedding_size, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_albert.py_docs.md)

### `loss_fct`

Occurrences: 19

Context: ...and sentence_order_label is not None:             loss_fct = CrossEntropyLoss()             masked_lm_loss =...

[View in documentation](modeling_albert.py_docs.md)

### `mask_token`

Occurrences: 1

Context: ...ained("albert/albert-base-v2")          >>> # add mask_token         >>> inputs = tokenizer("The capital of [M...

[View in documentation](modeling_albert.py_docs.md)

### `mask_token_id`

Occurrences: 2

Context: ...mask_token_index = (inputs.input_ids == tokenizer.mask_token_id)[0].nonzero(as_tuple=True)[0]         >>> predict...

[View in documentation](modeling_albert.py_docs.md)

### `mask_token_index`

Occurrences: 2

Context: ...       >>> # retrieve index of [MASK]         >>> mask_token_index = (inputs.input_ids == tokenizer.mask_token_id)[0...

[View in documentation](modeling_albert.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...        loss_fct = CrossEntropyLoss()             masked_lm_loss = loss_fct(prediction_scores.view(-1, self.config...

[View in documentation](modeling_albert.py_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...masking_utils import create_bidirectional_mask from ...modeling...

[View in documentation](modeling_albert.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...   self.position_embeddings = nn.Embedding(config.max_position_embeddings, config.embedding_size)         self.token_type_e...

[View in documentation](modeling_albert.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...beddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forwa...

[View in documentation](modeling_albert.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...ng_utils import create_bidirectional_mask from ...modeling_outputs import (     BaseModelOutput,     BaseModelOutput...

[View in documentation](modeling_albert.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import ALL_ATTENTION_FUNCTIONS, PreTrainedModel f...

[View in documentation](modeling_albert.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_albert.py_docs.md)

### `new_embeddings`

Occurrences: 5

Context: ...ions.decoder      def set_output_embeddings(self, new_embeddings: nn.Linear) -> None:         self.predictions.dec...

[View in documentation](modeling_albert.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ... "attentions": AlbertAttention,     }      @torch.no_grad()     def _init_weights(self, module):         ""...

[View in documentation](modeling_albert.py_docs.md)

### `num_attention_heads`

Occurrences: 6

Context: ...__init__()         if config.hidden_size % config.num_attention_heads != 0 and not hasattr(config, "embedding_size"):  ...

[View in documentation](modeling_albert.py_docs.md)

### `num_choices`

Occurrences: 8

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, num_choices, sequence_length)`):             Indices of input...

[View in documentation](modeling_albert.py_docs.md)

### `num_hidden_groups`

Occurrences: 2

Context: ...t([AlbertLayerGroup(config) for _ in range(config.num_hidden_groups)])      def forward(         self,         hidden...

[View in documentation](modeling_albert.py_docs.md)

### `num_hidden_layers`

Occurrences: 2

Context: ...idden_states)          for i in range(self.config.num_hidden_layers):             # Index of the hidden group        ...

[View in documentation](modeling_albert.py_docs.md)

### `num_labels`

Occurrences: 19

Context: ...classifier = nn.Linear(config.hidden_size, config.num_labels)      def forward(self, pooled_output: torch.Tens...

[View in documentation](modeling_albert.py_docs.md)

### `output_dropout`

Occurrences: 2

Context: ...config.attention_probs_dropout_prob)         self.output_dropout = nn.Dropout(config.hidden_dropout_prob)         ...

[View in documentation](modeling_albert.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...b_size, config.embedding_size, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(...

[View in documentation](modeling_albert.py_docs.md)

### `padding_idx`

Occurrences: 3

Context: ...bedding(config.vocab_size, config.embedding_size, padding_idx=config.pad_token_id)         self.position_embedd...

[View in documentation](modeling_albert.py_docs.md)

### `pooled_output`

Occurrences: 14

Context: ...    sequence_output = encoder_outputs[0]          pooled_output = self.pooler_activation(self.pooler(sequence_out...

[View in documentation](modeling_albert.py_docs.md)

### `pooler_activation`

Occurrences: 3

Context: ...hidden_size, config.hidden_size)             self.pooler_activation = nn.Tanh()         else:             self.pooler...

[View in documentation](modeling_albert.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,         )   @auto_docstring(     c...

[View in documentation](modeling_albert.py_docs.md)

### `position_embeddings`

Occurrences: 4

Context: ...ze, padding_idx=config.pad_token_id)         self.position_embeddings = nn.Embedding(config.max_position_embeddings, co...

[View in documentation](modeling_albert.py_docs.md)

### `position_ids`

Occurrences: 39

Context: ...nn.Dropout(config.hidden_dropout_prob)          # position_ids (1, len position emb) is contiguous in memory and...

[View in documentation](modeling_albert.py_docs.md)

### `post_init`

Occurrences: 7

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> nn.Embed...

[View in documentation](modeling_albert.py_docs.md)

### `predicted_token_id`

Occurrences: 2

Context: ...oken_id)[0].nonzero(as_tuple=True)[0]         >>> predicted_token_id = logits[0, mask_token_index].argmax(axis=-1)    ...

[View in documentation](modeling_albert.py_docs.md)

### `prediction_logits`

Occurrences: 5

Context: ...nce prediction         (classification) loss.     prediction_logits (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_albert.py_docs.md)

### `prediction_scores`

Occurrences: 8

Context: ...ence_output, pooled_output = outputs[:2]          prediction_scores = self.predictions(sequence_output)         sop_s...

[View in documentation](modeling_albert.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_albert.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... ALL_ATTENTION_FUNCTIONS, PreTrainedModel from ...processing_utils import Unpack from ...pytorch_utils import (     ...

[View in documentation](modeling_albert.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...el from ...processing_utils import Unpack from ...pytorch_utils import (     apply_chunking_to_forward, ) from .....

[View in documentation](modeling_albert.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...del(config, add_pooling_layer=False)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_albert.py_docs.md)

### `query_layer`

Occurrences: 2

Context: ...ention_head_size)          # get all proj         query_layer = self.query(hidden_states).view(*hidden_shape).t...

[View in documentation](modeling_albert.py_docs.md)

### `register_buffer`

Occurrences: 2

Context: ... memory and exported when serialized         self.register_buffer(             "position_ids", torch.arange(config....

[View in documentation](modeling_albert.py_docs.md)

### `reshaped_logits`

Occurrences: 3

Context: ...h.Tensor = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_albert.py_docs.md)

### `return_dict`

Occurrences: 6

Context: ...         inputs_embeds=inputs_embeds,             return_dict=True,             **kwargs,         )          se...

[View in documentation](modeling_albert.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...ts = tokenizer("The capital of [MASK] is Paris.", return_tensors="pt")         >>> with torch.no_grad():         ....

[View in documentation](modeling_albert.py_docs.md)

### `sentence_order_label`

Occurrences: 4

Context: ...abels: Optional[torch.LongTensor] = None,         sentence_order_label: Optional[torch.LongTensor] = None,         **kwa...

[View in documentation](modeling_albert.py_docs.md)

### `sentence_order_loss`

Occurrences: 2

Context: ....config.vocab_size), labels.view(-1))             sentence_order_loss = loss_fct(sop_scores.view(-1, 2), sentence_order...

[View in documentation](modeling_albert.py_docs.md)

### `seq_len_dim`

Occurrences: 2

Context: ...ard = config.chunk_size_feed_forward         self.seq_len_dim = 1         self.full_layer_layer_norm = nn.Layer...

[View in documentation](modeling_albert.py_docs.md)

### `seq_length`

Occurrences: 3

Context: ... = inputs_embeds.size()[:-1]          batch_size, seq_length = input_shape          if position_ids is None:  ...

[View in documentation](modeling_albert.py_docs.md)

### `sequence_length`

Occurrences: 8

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length, config.vocab_size)`):         Prediction scores ...

[View in documentation](modeling_albert.py_docs.md)

### `sequence_output`

Occurrences: 11

Context: ...ion_ids,             **kwargs,         )          sequence_output = encoder_outputs[0]          pooled_output = sel...

[View in documentation](modeling_albert.py_docs.md)

### `sequence_outputs`

Occurrences: 2

Context: ...ict=True,             **kwargs,         )         sequence_outputs = outputs[0]          prediction_scores = self.pr...

[View in documentation](modeling_albert.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value: nn.Embedding) -> None:         self....

[View in documentation](modeling_albert.py_docs.md)

### `set_output_embeddings`

Occurrences: 2

Context: ...         return self.predictions.decoder      def set_output_embeddings(self, new_embeddings: nn.Linear) -> None:        ...

[View in documentation](modeling_albert.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_albert.py_docs.md)

### `sop_classifier`

Occurrences: 2

Context: ....predictions = AlbertMLMHead(config)         self.sop_classifier = AlbertSOPHead(config)          # Initialize wei...

[View in documentation](modeling_albert.py_docs.md)

### `sop_logits`

Occurrences: 5

Context: ...es for each vocabulary token before SoftMax).     sop_logits (`torch.FloatTensor` of shape `(batch_size, 2)`):...

[View in documentation](modeling_albert.py_docs.md)

### `sop_scores`

Occurrences: 3

Context: ...cores = self.predictions(sequence_output)         sop_scores = self.sop_classifier(pooled_output)          tot...

[View in documentation](modeling_albert.py_docs.md)

### `start_logits`

Occurrences: 7

Context: ...Tensor = self.qa_outputs(sequence_output)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_albert.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_albert.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...beds: Optional[torch.FloatTensor] = None,         start_positions: Optional[torch.LongTensor] = None,         end_p...

[View in documentation](modeling_albert.py_docs.md)

### `token_type`

Occurrences: 1

Context: ... Construct the embeddings from word, position and token_type embeddings.     """      def __init__(self, confi...

[View in documentation](modeling_albert.py_docs.md)

### `token_type_embeddings`

Occurrences: 4

Context: ...n_embeddings, config.embedding_size)         self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.emb...

[View in documentation](modeling_albert.py_docs.md)

### `token_type_ids`

Occurrences: 36

Context: ...     )         self.register_buffer(             "token_type_ids", torch.zeros(self.position_ids.size(), dtype=tor...

[View in documentation](modeling_albert.py_docs.md)

### `torch`

Occurrences: 112

Context: ...aclass from typing import Optional, Union  import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_albert.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...al, Union  import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_albert.py_docs.md)

### `total_loss`

Occurrences: 6

Context: ...res = self.sop_classifier(pooled_output)          total_loss = None         if labels is not None and sentence...

[View in documentation](modeling_albert.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...ddings)         return embeddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward...

[View in documentation](modeling_albert.py_docs.md)

### `transformers.models.bert.modeling_bert.eager_attention_forward`

Occurrences: 1

Context: ...ddings)         return embeddings   # Copied from transformers.models.bert.modeling_bert.eager_attention_forward def eager_attention_forward(     module: nn.Modul...

[View in documentation](modeling_albert.py_docs.md)

### `type_vocab_size`

Occurrences: 1

Context: ... self.token_type_embeddings = nn.Embedding(config.type_vocab_size, config.embedding_size)          self.LayerNorm =...

[View in documentation](modeling_albert.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Callable from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_albert.py_docs.md)

### `value_layer`

Occurrences: 2

Context: ...ates).view(*hidden_shape).transpose(1, 2)         value_layer = self.value(hidden_states).view(*hidden_shape).t...

[View in documentation](modeling_albert.py_docs.md)

### `vocab_size`

Occurrences: 10

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.embedding_size, padding_idx=config.pad_to...

[View in documentation](modeling_albert.py_docs.md)

### `word`

Occurrences: 1

Context: ...odule):     """     Construct the embeddings from word, position and token_type embeddings.     """     ...

[View in documentation](modeling_albert.py_docs.md)

### `word_embeddings`

Occurrences: 8

Context: ...tConfig):         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.embeddin...

[View in documentation](modeling_albert.py_docs.md)

