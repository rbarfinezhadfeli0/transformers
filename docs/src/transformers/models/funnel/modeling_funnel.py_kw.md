# Keywords: modeling_funnel.py

**File**: `src/transformers/models/funnel/modeling_funnel.py`
**Keywords extracted**: 244

---

## Keyword Index

### `ACT2FN`

Occurrences: 3

Context: ...initialization as init from ...activations import ACT2FN from ...modeling_outputs import (     BaseModelOu...

[View in documentation](modeling_funnel.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...   ```python         >>> from transformers import AutoTokenizer, FunnelForPreTraining         >>> import torch   ...

[View in documentation](modeling_funnel.py_docs.md)

### `BCEWithLogitsLoss`

Occurrences: 3

Context: ...t torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initi...

[View in documentation](modeling_funnel.py_docs.md)

### `BaseModelOutput`

Occurrences: 8

Context: ...port ACT2FN from ...modeling_outputs import (     BaseModelOutput,     MaskedLMOutput,     MultipleChoiceModelOutpu...

[View in documentation](modeling_funnel.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 6

Context: ...import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init ...

[View in documentation](modeling_funnel.py_docs.md)

### `FloatTensor`

Occurrences: 6

Context: ...onal*, returned when `labels` is provided, `torch.FloatTensor` of shape `(1,)`):         Total loss of the ELEC...

[View in documentation](modeling_funnel.py_docs.md)

### `FunnelAttentionStructure`

Occurrences: 3

Context: ...out(embeddings)         return embeddings   class FunnelAttentionStructure(nn.Module):     """     Contains helpers for `Fun...

[View in documentation](modeling_funnel.py_docs.md)

### `FunnelBaseModel`

Occurrences: 4

Context: ...or any task-specific head on top.     """ ) class FunnelBaseModel(FunnelPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_funnel.py_docs.md)

### `FunnelClassificationHead`

Occurrences: 3

Context: ...ight[module.word_embeddings.padding_idx])   class FunnelClassificationHead(nn.Module):     def __init__(self, config: Funnel...

[View in documentation](modeling_funnel.py_docs.md)

### `FunnelConfig`

Occurrences: 19

Context: ...string, logging from .configuration_funnel import FunnelConfig   logger = logging.get_logger(__name__)   INF = 1...

[View in documentation](modeling_funnel.py_docs.md)

### `FunnelDecoder`

Occurrences: 2

Context: ... output[:, :target_len]     return output   class FunnelDecoder(nn.Module):     def __init__(self, config: Funnel...

[View in documentation](modeling_funnel.py_docs.md)

### `FunnelDiscriminatorPredictions`

Occurrences: 2

Context: ...hidden_states, attentions=all_attentions)   class FunnelDiscriminatorPredictions(nn.Module):     """Prediction module for the disc...

[View in documentation](modeling_funnel.py_docs.md)

### `FunnelEmbeddings`

Occurrences: 4

Context: ... logging.get_logger(__name__)   INF = 1e6   class FunnelEmbeddings(nn.Module):     def __init__(self, config: Funnel...

[View in documentation](modeling_funnel.py_docs.md)

### `FunnelEncoder`

Occurrences: 3

Context: ...n[1]) if output_attentions else (output,)   class FunnelEncoder(nn.Module):     def __init__(self, config: Funnel...

[View in documentation](modeling_funnel.py_docs.md)

### `FunnelForMaskedLM`

Occurrences: 2

Context: ...tes.attentions,         )   @auto_docstring class FunnelForMaskedLM(FunnelPreTrainedModel):     _tied_weights_keys = ...

[View in documentation](modeling_funnel.py_docs.md)

### `FunnelForMultipleChoice`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class FunnelForMultipleChoice(FunnelPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_funnel.py_docs.md)

### `FunnelForPreTraining`

Occurrences: 5

Context: ...string(     custom_intro="""     Output type of [`FunnelForPreTraining`].     """ ) class FunnelForPreTrainingOutput(Mod...

[View in documentation](modeling_funnel.py_docs.md)

### `FunnelForPreTrainingOutput`

Occurrences: 3

Context: ...type of [`FunnelForPreTraining`].     """ ) class FunnelForPreTrainingOutput(ModelOutput):     r"""     loss (*optional*, retu...

[View in documentation](modeling_funnel.py_docs.md)

### `FunnelForQuestionAnswering`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class FunnelForQuestionAnswering(FunnelPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_funnel.py_docs.md)

### `FunnelForSequenceClassification`

Occurrences: 2

Context: ...idden state) e.g. for GLUE tasks.     """ ) class FunnelForSequenceClassification(FunnelPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_funnel.py_docs.md)

### `FunnelForTokenClassification`

Occurrences: 2

Context: ...uts.attentions,         )   @auto_docstring class FunnelForTokenClassification(FunnelPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_funnel.py_docs.md)

### `FunnelLayer`

Occurrences: 3

Context: ...       return self.layer_norm(hidden + h)   class FunnelLayer(nn.Module):     def __init__(self, config: Funnel...

[View in documentation](modeling_funnel.py_docs.md)

### `FunnelModel`

Occurrences: 6

Context: ...   return encoder_outputs   @auto_docstring class FunnelModel(FunnelPreTrainedModel):     def __init__(self, co...

[View in documentation](modeling_funnel.py_docs.md)

### `FunnelPositionwiseFFN`

Occurrences: 2

Context: ...prob) if output_attentions else (output,)   class FunnelPositionwiseFFN(nn.Module):     def __init__(self, config: Funnel...

[View in documentation](modeling_funnel.py_docs.md)

### `FunnelPreTrainedModel`

Occurrences: 10

Context: ...-1)         return logits   @auto_docstring class FunnelPreTrainedModel(PreTrainedModel):     config: FunnelConfig     ba...

[View in documentation](modeling_funnel.py_docs.md)

### `FunnelRelMultiheadAttention`

Occurrences: 4

Context: ...ure(nn.Module):     """     Contains helpers for `FunnelRelMultiheadAttention `.     """      cls_token_type_id: int = 2      d...

[View in documentation](modeling_funnel.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...in and Carnegie Mellon University Authors and the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_funnel.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...config.pad_token_id)         self.layer_norm = nn.LayerNorm(config.d_model, eps=config.layer_norm_eps)       ...

[View in documentation](modeling_funnel.py_docs.md)

### `LongTensor`

Occurrences: 5

Context: ...iningOutput]:         r"""         labels (`torch.LongTensor` of shape `(batch_size, sequence_length)`, *optio...

[View in documentation](modeling_funnel.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from .configuration_funn...

[View in documentation](modeling_funnel.py_docs.md)

### `ModuleList`

Occurrences: 3

Context: ...tentionStructure(config)         self.blocks = nn.ModuleList(             [                 nn.ModuleList([Fun...

[View in documentation](modeling_funnel.py_docs.md)

### `MultipleChoiceModelOutput`

Occurrences: 3

Context: ...rt (     BaseModelOutput,     MaskedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceCl...

[View in documentation](modeling_funnel.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ..., ceil_mode=True)         else:             raise NotImplementedError("The supported modes are 'mean', 'max' and 'min'....

[View in documentation](modeling_funnel.py_docs.md)

### `Optional`

Occurrences: 77

Context: ...m dataclasses import dataclass from typing import Optional, Union  import numpy as np import torch from torc...

[View in documentation](modeling_funnel.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...ClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import ModelOutput, auto_docstring,...

[View in documentation](modeling_funnel.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch Funnel Transformer model."""  from dataclasses im...

[View in documentation](modeling_funnel.py_docs.md)

### `QuestionAnsweringModelOutput`

Occurrences: 3

Context: ...askedLMOutput,     MultipleChoiceModelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifie...

[View in documentation](modeling_funnel.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 3

Context: ...odelOutput,     QuestionAnsweringModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_ut...

[View in documentation](modeling_funnel.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ... scores of the head (scores for each token before SoftMax).     """      loss: Optional[torch.FloatTensor] ...

[View in documentation](modeling_funnel.py_docs.md)

### `TokenClassifierOutput`

Occurrences: 3

Context: ...ingModelOutput,     SequenceClassifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel ...

[View in documentation](modeling_funnel.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ... and inputs_embeds is not None:             raise ValueError("You cannot specify both input_ids and inputs_emb...

[View in documentation](modeling_funnel.py_docs.md)

### `__init__`

Occurrences: 34

Context: ... 1e6   class FunnelEmbeddings(nn.Module):     def __init__(self, config: FunnelConfig) -> None:         supe...

[View in documentation](modeling_funnel.py_docs.md)

### `_init_weights`

Occurrences: 1

Context: ...l_prefix = "funnel"      @torch.no_grad()     def _init_weights(self, module):         classname = module.__class...

[View in documentation](modeling_funnel.py_docs.md)

### `_relative_shift_gather`

Occurrences: 2

Context: ..., cls_mask)         return attention_inputs   def _relative_shift_gather(positional_attn: torch.Tensor, context_len: int, ...

[View in documentation](modeling_funnel.py_docs.md)

### `activation_dropout`

Occurrences: 3

Context: ...function = ACT2FN[config.hidden_act]         self.activation_dropout = nn.Dropout(config.activation_dropout)         s...

[View in documentation](modeling_funnel.py_docs.md)

### `activation_function`

Occurrences: 2

Context: ...near(config.d_model, config.d_inner)         self.activation_function = ACT2FN[config.hidden_act]         self.activati...

[View in documentation](modeling_funnel.py_docs.md)

### `active_labels`

Occurrences: 2

Context: ...nce_output.shape[1])[active_loss]                 active_labels = labels[active_loss]                 loss = loss...

[View in documentation](modeling_funnel.py_docs.md)

### `active_logits`

Occurrences: 2

Context: ...or_sequence_output.shape[1]) == 1                 active_logits = logits.view(-1, discriminator_sequence_output.s...

[View in documentation](modeling_funnel.py_docs.md)

### `active_loss`

Occurrences: 3

Context: ...   if attention_mask is not None:                 active_loss = attention_mask.view(-1, discriminator_sequence_...

[View in documentation](modeling_funnel.py_docs.md)

### `all_attentions`

Occurrences: 10

Context: ...mbeds,) if output_hidden_states else None         all_attentions = () if output_attentions else None          for ...

[View in documentation](modeling_funnel.py_docs.md)

### `all_hidden_states`

Occurrences: 10

Context: ...        )         hidden = inputs_embeds          all_hidden_states = (inputs_embeds,) if output_hidden_states else N...

[View in documentation](modeling_funnel.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ... = nn.Dropout(config.hidden_dropout)         self.attention_dropout = nn.Dropout(config.attention_dropout)          s...

[View in documentation](modeling_funnel.py_docs.md)

### `attention_inputs`

Occurrences: 22

Context: ... def pre_attention_pooling(         self, output, attention_inputs: tuple[torch.Tensor]     ) -> tuple[torch.Tensor,...

[View in documentation](modeling_funnel.py_docs.md)

### `attention_mask`

Occurrences: 60

Context: ...elf,         inputs_embeds: torch.Tensor,         attention_mask: Optional[torch.Tensor] = None,         token_typ...

[View in documentation](modeling_funnel.py_docs.md)

### `attention_structure`

Occurrences: 6

Context: ...nit__()         self.config = config         self.attention_structure = FunnelAttentionStructure(config)         self.b...

[View in documentation](modeling_funnel.py_docs.md)

### `attention_type`

Occurrences: 5

Context: ...odel = self.config.d_model         if self.config.attention_type == "factorized":             # Notations from the...

[View in documentation](modeling_funnel.py_docs.md)

### `attn_out`

Occurrences: 4

Context: ...hape shape batch_size x seq_len x d_model         attn_out = self.post_proj(attn_vec.reshape(batch_size, seq...

[View in documentation](modeling_funnel.py_docs.md)

### `attn_prob`

Occurrences: 5

Context: ....float())         # attention probability         attn_prob = torch.softmax(attn_score, dim=-1, dtype=dtype) ...

[View in documentation](modeling_funnel.py_docs.md)

### `attn_score`

Occurrences: 7

Context: ...s_mask)          # merge attention scores         attn_score = content_score + positional_attn + token_type_at...

[View in documentation](modeling_funnel.py_docs.md)

### `attn_vec`

Occurrences: 2

Context: ...pe batch_size x seq_len x n_head x d_head         attn_vec = torch.einsum("bnij,bjnd->bind", attn_prob, v_he...

[View in documentation](modeling_funnel.py_docs.md)

### `auto_docstring`

Occurrences: 19

Context: ...PreTrainedModel from ...utils import ModelOutput, auto_docstring, logging from .configuration_funnel import Funnel...

[View in documentation](modeling_funnel.py_docs.md)

### `axis_slice`

Occurrences: 2

Context: ...egative axis         axis %= tensor.ndim          axis_slice = (             slice(None, -1, 2) if self.config...

[View in documentation](modeling_funnel.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ...el(PreTrainedModel):     config: FunnelConfig     base_model_prefix = "funnel"      @torch.no_grad()     def _init_we...

[View in documentation](modeling_funnel.py_docs.md)

### `batch_size`

Occurrences: 36

Context: ...f the model."""         # inputs_embeds has shape batch_size x seq_len x d_model         # attention_mask and ...

[View in documentation](modeling_funnel.py_docs.md)

### `block_index`

Occurrences: 21

Context: ...        position_embeds_list = []             for block_index in range(0, self.config.num_blocks):             ...

[View in documentation](modeling_funnel.py_docs.md)

### `block_repeats`

Occurrences: 1

Context: ...            for repeat_index in range(self.config.block_repeats[block_index]):                     do_pooling = (...

[View in documentation](modeling_funnel.py_docs.md)

### `block_size`

Occurrences: 2

Context: ...([FunnelLayer(config, block_index) for _ in range(block_size)])                 for block_index, block_size in...

[View in documentation](modeling_funnel.py_docs.md)

### `block_sizes`

Occurrences: 3

Context: ...  for block_index, block_size in enumerate(config.block_sizes)             ]         )      def forward(       ...

[View in documentation](modeling_funnel.py_docs.md)

### `ceil_mode`

Occurrences: 3

Context: ...ctional.avg_pool2d(tensor, stride, stride=stride, ceil_mode=True)         elif mode == "max":             ten...

[View in documentation](modeling_funnel.py_docs.md)

### `cls_ids`

Occurrences: 3

Context: ...cls> as in the same segment as both A & B         cls_ids = token_type_ids == self.cls_token_type_id       ...

[View in documentation](modeling_funnel.py_docs.md)

### `cls_mask`

Occurrences: 21

Context: ...) if token_type_ids is not None else None         cls_mask = (             nn.functional.pad(inputs_embeds.n...

[View in documentation](modeling_funnel.py_docs.md)

### `cls_mat`

Occurrences: 2

Context: ... token_type_ids == self.cls_token_type_id         cls_mat = cls_ids[:, :, None] | cls_ids[:, None]         ...

[View in documentation](modeling_funnel.py_docs.md)

### `cls_pos`

Occurrences: 2

Context: ... # will be at `1 - 2 ** block_index`.             cls_pos = pos_id.new_tensor([-(2**block_index) + 1])     ...

[View in documentation](modeling_funnel.py_docs.md)

### `cls_slice`

Occurrences: 2

Context: ...         if self.config.separate_cls:             cls_slice = [slice(None)] * axis + [slice(None, 1)]        ...

[View in documentation](modeling_funnel.py_docs.md)

### `cls_token_type_id`

Occurrences: 2

Context: ... for `FunnelRelMultiheadAttention `.     """      cls_token_type_id: int = 2      def __init__(self, config: FunnelCo...

[View in documentation](modeling_funnel.py_docs.md)

### `configuration_funnel`

Occurrences: 1

Context: ...import ModelOutput, auto_docstring, logging from .configuration_funnel import FunnelConfig   logger = logging.get_logger...

[View in documentation](modeling_funnel.py_docs.md)

### `content_score`

Occurrences: 2

Context: ...tch_size x n_head x seq_len x context_len         content_score = torch.einsum("bind,bjnd->bnij", q_head + r_w_bi...

[View in documentation](modeling_funnel.py_docs.md)

### `context_len`

Occurrences: 25

Context: ...ative_shift_gather(positional_attn: torch.Tensor, context_len: int, shift: int) -> torch.Tensor:     batch_size...

[View in documentation](modeling_funnel.py_docs.md)

### `cos_dropout`

Occurrences: 3

Context: ... = nn.Dropout(config.hidden_dropout)         self.cos_dropout = nn.Dropout(config.hidden_dropout)         # Tra...

[View in documentation](modeling_funnel.py_docs.md)

### `cos_embed`

Occurrences: 6

Context: ...embed_d = self.sin_dropout(sin_embed)             cos_embed = torch.cos(sinusoid)             cos_embed_d = s...

[View in documentation](modeling_funnel.py_docs.md)

### `cos_embed_d`

Occurrences: 3

Context: ...      cos_embed = torch.cos(sinusoid)             cos_embed_d = self.cos_dropout(cos_embed)             # This ...

[View in documentation](modeling_funnel.py_docs.md)

### `custom_intro`

Occurrences: 4

Context: ...ear_out(hidden)   @dataclass @auto_docstring(     custom_intro="""     Output type of [`FunnelForPreTraining`]. ...

[View in documentation](modeling_funnel.py_docs.md)

### `d_head`

Occurrences: 29

Context: ...lock_index = block_index         d_model, n_head, d_head = config.d_model, config.n_head, config.d_head   ...

[View in documentation](modeling_funnel.py_docs.md)

### `d_inner`

Occurrences: 2

Context: ... self.linear_1 = nn.Linear(config.d_model, config.d_inner)         self.activation_function = ACT2FN[config...

[View in documentation](modeling_funnel.py_docs.md)

### `d_model`

Occurrences: 38

Context: ...id)         self.layer_norm = nn.LayerNorm(config.d_model, eps=config.layer_norm_eps)         self.dropout ...

[View in documentation](modeling_funnel.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...el Transformer model."""  from dataclasses import dataclass from typing import Optional, Union  import numpy ...

[View in documentation](modeling_funnel.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...se. """PyTorch Funnel Transformer model."""  from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_funnel.py_docs.md)

### `decoder_outputs`

Occurrences: 7

Context: ...      return_dict=return_dict,         )          decoder_outputs = self.decoder(             final_hidden=encoder_...

[View in documentation](modeling_funnel.py_docs.md)

### `dense_prediction`

Occurrences: 2

Context: ...near(config.d_model, config.d_model)         self.dense_prediction = nn.Linear(config.d_model, 1)      def forward(s...

[View in documentation](modeling_funnel.py_docs.md)

### `diff_token_type`

Occurrences: 2

Context: ...   # Shapes batch_size x n_head x seq_len         diff_token_type, same_token_type = torch.split(token_type_bias, 1...

[View in documentation](modeling_funnel.py_docs.md)

### `discriminator_hidden_states`

Occurrences: 7

Context: ....Linear(config.d_model, 1)      def forward(self, discriminator_hidden_states: torch.Tensor) -> torch.Tensor:         hidden_st...

[View in documentation](modeling_funnel.py_docs.md)

### `discriminator_predictions`

Occurrences: 2

Context: ...   self.funnel = FunnelModel(config)         self.discriminator_predictions = FunnelDiscriminatorPredictions(config)         ...

[View in documentation](modeling_funnel.py_docs.md)

### `discriminator_sequence_output`

Occurrences: 5

Context: ...       return_dict=return_dict,         )         discriminator_sequence_output = discriminator_hidden_states[0]          logits ...

[View in documentation](modeling_funnel.py_docs.md)

### `do_pooling`

Occurrences: 3

Context: ....block_repeats[block_index]):                     do_pooling = (repeat_index == 0) and (layer_index == 0) and ...

[View in documentation](modeling_funnel.py_docs.md)

### `enc_slice`

Occurrences: 2

Context: ...e_seq else slice(None, None, 2)         )         enc_slice = [slice(None)] * axis + [axis_slice]         if ...

[View in documentation](modeling_funnel.py_docs.md)

### `encoder_outputs`

Occurrences: 9

Context: ...(input_ids, inputs_embeds=inputs_embeds)          encoder_outputs = self.encoder(             inputs_embeds,       ...

[View in documentation](modeling_funnel.py_docs.md)

### `end_logits`

Occurrences: 7

Context: ..._outputs(last_hidden_state)         start_logits, end_logits = logits.split(1, dim=-1)         start_logits = ...

[View in documentation](modeling_funnel.py_docs.md)

### `end_loss`

Occurrences: 2

Context: ...ss_fct(start_logits, start_positions)             end_loss = loss_fct(end_logits, end_positions)            ...

[View in documentation](modeling_funnel.py_docs.md)

### `end_positions`

Occurrences: 8

Context: ...positions: Optional[torch.Tensor] = None,         end_positions: Optional[torch.Tensor] = None,         output_at...

[View in documentation](modeling_funnel.py_docs.md)

### `fan_in`

Occurrences: 2

Context: ...ializer_std is None:                     fan_out, fan_in = module.weight.shape                     std = n...

[View in documentation](modeling_funnel.py_docs.md)

### `fan_out`

Occurrences: 2

Context: ...nfig.initializer_std is None:                     fan_out, fan_in = module.weight.shape                    ...

[View in documentation](modeling_funnel.py_docs.md)

### `final_hidden`

Occurrences: 3

Context: ...layers)])      def forward(         self,         final_hidden: torch.Tensor,         first_block_hidden: torch....

[View in documentation](modeling_funnel.py_docs.md)

### `first_block_hidden`

Occurrences: 4

Context: ...self,         final_hidden: torch.Tensor,         first_block_hidden: torch.Tensor,         attention_mask: Optional[t...

[View in documentation](modeling_funnel.py_docs.md)

### `forward`

Occurrences: 16

Context: ...pout = nn.Dropout(config.hidden_dropout)      def forward(         self, input_ids: Optional[torch.Tensor] ...

[View in documentation](modeling_funnel.py_docs.md)

### `freq_seq`

Occurrences: 4

Context: ...torch.int64, device=device).to(dtype)             freq_seq = torch.arange(0, d_model // 2, 1.0, dtype=torch....

[View in documentation](modeling_funnel.py_docs.md)

### `from`

Occurrences: 17

Context: ...License. """PyTorch Funnel Transformer model."""  from dataclasses import dataclass from typing import O...

[View in documentation](modeling_funnel.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...port torch          >>> tokenizer = AutoTokenizer.from_pretrained("funnel-transformer/small")         >>> model = F...

[View in documentation](modeling_funnel.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...inal processing         self.post_init()      def get_input_embeddings(self) -> nn.Embedding:         return self.embedd...

[View in documentation](modeling_funnel.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ion_funnel import FunnelConfig   logger = logging.get_logger(__name__)   INF = 1e6   class FunnelEmbeddings(nn...

[View in documentation](modeling_funnel.py_docs.md)

### `get_output_embeddings`

Occurrences: 1

Context: ...inal processing         self.post_init()      def get_output_embeddings(self) -> nn.Linear:         return self.lm_head  ...

[View in documentation](modeling_funnel.py_docs.md)

### `get_position_embeds`

Occurrences: 2

Context: ...uts_embeds.size(1)         position_embeds = self.get_position_embeds(seq_len, inputs_embeds.dtype, inputs_embeds.devic...

[View in documentation](modeling_funnel.py_docs.md)

### `hidden_act`

Occurrences: 2

Context: ...         self.activation_function = ACT2FN[config.hidden_act]         self.activation_dropout = nn.Dropout(con...

[View in documentation](modeling_funnel.py_docs.md)

### `hidden_dropout`

Occurrences: 9

Context: ...orm_eps)         self.dropout = nn.Dropout(config.hidden_dropout)      def forward(         self, input_ids: Optio...

[View in documentation](modeling_funnel.py_docs.md)

### `hidden_size`

Occurrences: 3

Context: ...beddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.la...

[View in documentation](modeling_funnel.py_docs.md)

### `hidden_states`

Occurrences: 22

Context: ... return BaseModelOutput(last_hidden_state=hidden, hidden_states=all_hidden_states, attentions=all_attentions)   d...

[View in documentation](modeling_funnel.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...d_index)              loss_fct = CrossEntropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(...

[View in documentation](modeling_funnel.py_docs.md)

### `ignored_index`

Occurrences: 4

Context: ...r model inputs, we ignore these terms             ignored_index = start_logits.size(1)             start_position...

[View in documentation](modeling_funnel.py_docs.md)

### `init_attention_inputs`

Occurrences: 3

Context: ...ivided.         self.pooling_mult = None      def init_attention_inputs(         self,         inputs_embeds: torch.Tenso...

[View in documentation](modeling_funnel.py_docs.md)

### `initialization`

Occurrences: 1

Context: ...sLoss, CrossEntropyLoss, MSELoss  from ... import initialization as init from ...activations import ACT2FN from .....

[View in documentation](modeling_funnel.py_docs.md)

### `initializer_range`

Occurrences: 5

Context: ...     init.uniform_(module.r_w_bias, b=self.config.initializer_range)             init.uniform_(module.r_r_bias, b=sel...

[View in documentation](modeling_funnel.py_docs.md)

### `initializer_std`

Occurrences: 4

Context: ...None) is not None:                 if self.config.initializer_std is None:                     fan_out, fan_in = mo...

[View in documentation](modeling_funnel.py_docs.md)

### `input_ids`

Occurrences: 43

Context: ...g.hidden_dropout)      def forward(         self, input_ids: Optional[torch.Tensor] = None, inputs_embeds: Op...

[View in documentation](modeling_funnel.py_docs.md)

### `input_shape`

Occurrences: 8

Context: ...ntion_mask(input_ids, attention_mask)             input_shape = input_ids.size()         elif inputs_embeds is ...

[View in documentation](modeling_funnel.py_docs.md)

### `inputs_embeds`

Occurrences: 61

Context: ...  self, input_ids: Optional[torch.Tensor] = None, inputs_embeds: Optional[torch.Tensor] = None     ) -> torch.Ten...

[View in documentation](modeling_funnel.py_docs.md)

### `inv_freq`

Occurrences: 4

Context: ...torch.int64, device=device).to(dtype)             inv_freq = 1 / (10000 ** (freq_seq / (d_model // 2)))     ...

[View in documentation](modeling_funnel.py_docs.md)

### `k_head`

Occurrences: 4

Context: ..._model, n_head * d_head, bias=False)         self.k_head = nn.Linear(d_model, n_head * d_head)         sel...

[View in documentation](modeling_funnel.py_docs.md)

### `last_hidden_state`

Occurrences: 15

Context: ... if v is not None)         return BaseModelOutput(last_hidden_state=hidden, hidden_states=all_hidden_states, attentio...

[View in documentation](modeling_funnel.py_docs.md)

### `layer_index`

Occurrences: 2

Context: ...ttention_inputs                 )             for layer_index, layer in enumerate(block):                 for r...

[View in documentation](modeling_funnel.py_docs.md)

### `layer_norm`

Occurrences: 6

Context: ...ze, padding_idx=config.pad_token_id)         self.layer_norm = nn.LayerNorm(config.d_model, eps=config.layer_n...

[View in documentation](modeling_funnel.py_docs.md)

### `layer_norm_eps`

Occurrences: 3

Context: ...er_norm = nn.LayerNorm(config.d_model, eps=config.layer_norm_eps)         self.dropout = nn.Dropout(config.hidden_...

[View in documentation](modeling_funnel.py_docs.md)

### `layer_output`

Occurrences: 6

Context: ... query = key = value = hidden                     layer_output = layer(query, key, value, attention_inputs, outp...

[View in documentation](modeling_funnel.py_docs.md)

### `linear_hidden`

Occurrences: 2

Context: ... -> None:         super().__init__()         self.linear_hidden = nn.Linear(config.d_model, config.d_model)      ...

[View in documentation](modeling_funnel.py_docs.md)

### `linear_out`

Occurrences: 2

Context: ... = nn.Dropout(config.hidden_dropout)         self.linear_out = nn.Linear(config.d_model, n_labels)      def fo...

[View in documentation](modeling_funnel.py_docs.md)

### `lm_head`

Occurrences: 5

Context: ...unnelPreTrainedModel):     _tied_weights_keys = {"lm_head.weight": "funnel.embeddings.word_embeddings.weigh...

[View in documentation](modeling_funnel.py_docs.md)

### `loss_fct`

Occurrences: 19

Context: ...= None         if labels is not None:             loss_fct = nn.BCEWithLogitsLoss()             if attention...

[View in documentation](modeling_funnel.py_docs.md)

### `masked_lm_loss`

Occurrences: 5

Context: ...logits = self.lm_head(last_hidden_state)          masked_lm_loss = None         if labels is not None:            ...

[View in documentation](modeling_funnel.py_docs.md)

### `max_dist`

Occurrences: 2

Context: ...     num_remove = shift * len(pooled_pos)         max_dist = ref_point + num_remove * stride         min_dis...

[View in documentation](modeling_funnel.py_docs.md)

### `max_rel_len`

Occurrences: 7

Context: ...-> torch.Tensor:     batch_size, n_head, seq_len, max_rel_len = positional_attn.shape     # max_rel_len = 2 * c...

[View in documentation](modeling_funnel.py_docs.md)

### `min_dist`

Occurrences: 2

Context: ...ax_dist = ref_point + num_remove * stride         min_dist = pooled_pos[0] - pos[-1]          return torch.a...

[View in documentation](modeling_funnel.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...as init from ...activations import ACT2FN from ...modeling_outputs import (     BaseModelOutput,     MaskedLMOutput,...

[View in documentation](modeling_funnel.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...ifierOutput,     TokenClassifierOutput, ) from ...modeling_utils import PreTrainedModel from ...utils import Model...

[View in documentation](modeling_funnel.py_docs.md)

### `multi_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "multi_label_classification"              if self.config.problem_type == "reg...

[View in documentation](modeling_funnel.py_docs.md)

### `n_head`

Occurrences: 42

Context: ...int, shift: int) -> torch.Tensor:     batch_size, n_head, seq_len, max_rel_len = positional_attn.shape    ...

[View in documentation](modeling_funnel.py_docs.md)

### `n_labels`

Occurrences: 2

Context: ...le):     def __init__(self, config: FunnelConfig, n_labels: int) -> None:         super().__init__()        ...

[View in documentation](modeling_funnel.py_docs.md)

### `new_embeddings`

Occurrences: 6

Context: ...rd_embeddings      def set_input_embeddings(self, new_embeddings: nn.Embedding) -> None:         self.embeddings.w...

[View in documentation](modeling_funnel.py_docs.md)

### `new_ones`

Occurrences: 1

Context: ...k = (             nn.functional.pad(inputs_embeds.new_ones([seq_len - 1, seq_len - 1]), (1, 0, 1, 0))       ...

[View in documentation](modeling_funnel.py_docs.md)

### `new_tensor`

Occurrences: 1

Context: ...- 2 ** block_index`.             cls_pos = pos_id.new_tensor([-(2**block_index) + 1])             pooled_pos_i...

[View in documentation](modeling_funnel.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...nfig     base_model_prefix = "funnel"      @torch.no_grad()     def _init_weights(self, module):         cl...

[View in documentation](modeling_funnel.py_docs.md)

### `num_blocks`

Occurrences: 1

Context: ...          for block_index in range(0, self.config.num_blocks):                 # For each block with block_ind...

[View in documentation](modeling_funnel.py_docs.md)

### `num_choices`

Occurrences: 4

Context: ... loss. Indices should be in `[0, ...,             num_choices-1]` where `num_choices` is the size of the second...

[View in documentation](modeling_funnel.py_docs.md)

### `num_decoder_layers`

Occurrences: 1

Context: ...ist([FunnelLayer(config, 0) for _ in range(config.num_decoder_layers)])      def forward(         self,         final_...

[View in documentation](modeling_funnel.py_docs.md)

### `num_labels`

Occurrences: 18

Context: ...ne:         super().__init__(config)         self.num_labels = config.num_labels         self.config = config ...

[View in documentation](modeling_funnel.py_docs.md)

### `num_remove`

Occurrences: 2

Context: ...       ref_point = pooled_pos[0] - pos[0]         num_remove = shift * len(pooled_pos)         max_dist = ref_...

[View in documentation](modeling_funnel.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...aclass from typing import Optional, Union  import numpy as np import torch from torch import nn from torc...

[View in documentation](modeling_funnel.py_docs.md)

### `output_attentions`

Occurrences: 52

Context: ...   attention_inputs: tuple[torch.Tensor],         output_attentions: bool = False,     ) -> tuple[torch.Tensor, ...]:...

[View in documentation](modeling_funnel.py_docs.md)

### `output_hidden_states`

Occurrences: 41

Context: ...         output_attentions: bool = False,         output_hidden_states: bool = False,         return_dict: bool = True, ...

[View in documentation](modeling_funnel.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...ocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.layer_norm = nn.LayerNorm(config.d_...

[View in documentation](modeling_funnel.py_docs.md)

### `padding_idx`

Occurrences: 3

Context: ....Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token_id)         self.layer_norm = nn...

[View in documentation](modeling_funnel.py_docs.md)

### `pool_q_only`

Occurrences: 3

Context: ...ls_mask = attention_inputs         if self.config.pool_q_only:             if self.config.attention_type == "fa...

[View in documentation](modeling_funnel.py_docs.md)

### `pool_tensor`

Occurrences: 6

Context: ...s=axis)         return tensor[enc_slice]      def pool_tensor(         self, tensor: Union[torch.Tensor, tuple[...

[View in documentation](modeling_funnel.py_docs.md)

### `pooled_hidden`

Occurrences: 3

Context: ... > 0             if pooling_flag:                 pooled_hidden, attention_inputs = self.attention_structure.pre_...

[View in documentation](modeling_funnel.py_docs.md)

### `pooled_output`

Occurrences: 4

Context: ...)          last_hidden_state = outputs[0]         pooled_output = last_hidden_state[:, 0]         logits = self.c...

[View in documentation](modeling_funnel.py_docs.md)

### `pooled_pos`

Occurrences: 11

Context: ...torch.int64, device=device).to(dtype)             pooled_pos = pos             position_embeds_list = []      ...

[View in documentation](modeling_funnel.py_docs.md)

### `pooled_pos_id`

Occurrences: 2

Context: ...d.new_tensor([-(2**block_index) + 1])             pooled_pos_id = pos_id[1:-1] if self.config.truncate_seq else p...

[View in documentation](modeling_funnel.py_docs.md)

### `pooling_flag`

Occurrences: 5

Context: ...dex, block in enumerate(self.blocks):             pooling_flag = hidden.size(1) > (2 if self.config.separate_cls...

[View in documentation](modeling_funnel.py_docs.md)

### `pooling_mult`

Occurrences: 4

Context: ...quence length was         # divided.         self.pooling_mult = None      def init_attention_inputs(         se...

[View in documentation](modeling_funnel.py_docs.md)

### `pooling_type`

Occurrences: 2

Context: ...utput = self.pool_tensor(output, mode=self.config.pooling_type)         else:             self.pooling_mult *= 2...

[View in documentation](modeling_funnel.py_docs.md)

### `pos_embed`

Occurrences: 3

Context: ...self.cos_dropout(torch.cos(sinusoid))             pos_embed = torch.cat([sin_embed, cos_embed], dim=-1)      ...

[View in documentation](modeling_funnel.py_docs.md)

### `pos_id`

Occurrences: 6

Context: ...sition_embeds_list      def stride_pool_pos(self, pos_id: torch.Tensor, block_index: int):         """    ...

[View in documentation](modeling_funnel.py_docs.md)

### `pos_seq`

Occurrences: 2

Context: ... the matrices phi, psi, pi and omega.             pos_seq = torch.arange(0, seq_len, 1.0, dtype=torch.int64...

[View in documentation](modeling_funnel.py_docs.md)

### `position_embeds`

Occurrences: 19

Context: ...seq_len = seq_len = inputs_embeds.size(1)         position_embeds = self.get_position_embeds(seq_len, inputs_embeds...

[View in documentation](modeling_funnel.py_docs.md)

### `position_embeds_list`

Occurrences: 3

Context: ...o(dtype)             pooled_pos = pos             position_embeds_list = []             for block_index in range(0, self...

[View in documentation](modeling_funnel.py_docs.md)

### `position_embeds_no_pooling`

Occurrences: 2

Context: ....expand(rel_pos.size(0), d_model)                 position_embeds_no_pooling = torch.gather(pos_embed, 0, rel_pos)            ...

[View in documentation](modeling_funnel.py_docs.md)

### `position_embeds_pooling`

Occurrences: 3

Context: ...         if block_index == 0:                     position_embeds_pooling = None                 else:                     ...

[View in documentation](modeling_funnel.py_docs.md)

### `position_ids`

Occurrences: 1

Context: ..._type_ids: Optional[torch.Tensor] = None,         position_ids: Optional[torch.Tensor] = None,         inputs_em...

[View in documentation](modeling_funnel.py_docs.md)

### `positional_attn`

Occurrences: 20

Context: ...urn attention_inputs   def _relative_shift_gather(positional_attn: torch.Tensor, context_len: int, shift: int) -> t...

[View in documentation](modeling_funnel.py_docs.md)

### `post_attention_pooling`

Occurrences: 2

Context: ...         return output, attention_inputs      def post_attention_pooling(self, attention_inputs: tuple[torch.Tensor]) -> t...

[View in documentation](modeling_funnel.py_docs.md)

### `post_init`

Occurrences: 8

Context: ...e weights and apply final processing         self.post_init()      def get_input_embeddings(self) -> nn.Embed...

[View in documentation](modeling_funnel.py_docs.md)

### `post_proj`

Occurrences: 2

Context: ...r(torch.zeros([2, n_head, d_head]))          self.post_proj = nn.Linear(n_head * d_head, d_model)         sel...

[View in documentation](modeling_funnel.py_docs.md)

### `pre_attention_pooling`

Occurrences: 2

Context: ...eturn tensor[:, 0]         return tensor      def pre_attention_pooling(         self, output, attention_inputs: tuple[to...

[View in documentation](modeling_funnel.py_docs.md)

### `prediction_logits`

Occurrences: 4

Context: ...)          last_hidden_state = outputs[0]         prediction_logits = self.lm_head(last_hidden_state)          masked...

[View in documentation](modeling_funnel.py_docs.md)

### `problem_type`

Occurrences: 7

Context: ...if labels is not None:             if self.config.problem_type is None:                 if self.num_labels == 1:...

[View in documentation](modeling_funnel.py_docs.md)

### `q_head`

Occurrences: 17

Context: ...n.Dropout(config.attention_dropout)          self.q_head = nn.Linear(d_model, n_head * d_head, bias=False)...

[View in documentation](modeling_funnel.py_docs.md)

### `q_r_attention`

Occurrences: 3

Context: ...tch_size x sea_len x n_head x d_model             q_r_attention = torch.einsum("binh,dnh->bind", q_head + u, w_r)...

[View in documentation](modeling_funnel.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...   self.funnel = FunnelModel(config)         self.qa_outputs = nn.Linear(config.hidden_size, config.num_labels...

[View in documentation](modeling_funnel.py_docs.md)

### `r_head`

Occurrences: 2

Context: ... Shape max_rel_len x n_head x d_model             r_head = torch.einsum("td,dnh->tnh", r, w_r)            ...

[View in documentation](modeling_funnel.py_docs.md)

### `r_kernel`

Occurrences: 4

Context: ...meter(torch.zeros([n_head, d_head]))         self.r_kernel = nn.Parameter(torch.zeros([d_model, n_head, d_he...

[View in documentation](modeling_funnel.py_docs.md)

### `r_r_bias`

Occurrences: 4

Context: ...meter(torch.zeros([n_head, d_head]))         self.r_r_bias = nn.Parameter(torch.zeros([n_head, d_head]))    ...

[View in documentation](modeling_funnel.py_docs.md)

### `r_s_bias`

Occurrences: 5

Context: ...ch.zeros([d_model, n_head, d_head]))         self.r_s_bias = nn.Parameter(torch.zeros([n_head, d_head]))    ...

[View in documentation](modeling_funnel.py_docs.md)

### `r_w_bias`

Occurrences: 5

Context: ...nn.Linear(d_model, n_head * d_head)          self.r_w_bias = nn.Parameter(torch.zeros([n_head, d_head]))    ...

[View in documentation](modeling_funnel.py_docs.md)

### `ref_point`

Occurrences: 2

Context: ...os is None:             pooled_pos = pos          ref_point = pooled_pos[0] - pos[0]         num_remove = shi...

[View in documentation](modeling_funnel.py_docs.md)

### `rel_pos`

Occurrences: 14

Context: ...ride = 2 ** (block_index - 1)                     rel_pos = self.relative_pos(pos, stride, pooled_pos, shif...

[View in documentation](modeling_funnel.py_docs.md)

### `rel_pos_id`

Occurrences: 3

Context: ...elative positions for the first input             rel_pos_id = torch.arange(-seq_len * 2, seq_len * 2, 1.0, dt...

[View in documentation](modeling_funnel.py_docs.md)

### `relative_pos`

Occurrences: 3

Context: ...ock_index - 1)                     rel_pos = self.relative_pos(pos, stride, pooled_pos, shift=2)                ...

[View in documentation](modeling_funnel.py_docs.md)

### `relative_positional_attention`

Occurrences: 2

Context: ...        self.scale = 1.0 / (d_head**0.5)      def relative_positional_attention(self, position_embeds, q_head, context_len, cls_m...

[View in documentation](modeling_funnel.py_docs.md)

### `relative_token_type_attention`

Occurrences: 2

Context: ... cls_mask         return positional_attn      def relative_token_type_attention(self, token_type_mat, q_head, cls_mask=None):    ...

[View in documentation](modeling_funnel.py_docs.md)

### `repeat_index`

Occurrences: 2

Context: ...x, layer in enumerate(block):                 for repeat_index in range(self.config.block_repeats[block_index]):...

[View in documentation](modeling_funnel.py_docs.md)

### `repeat_interleave`

Occurrences: 1

Context: ... x[:, :1]         x = x[:, 1:]     output = torch.repeat_interleave(x, repeats=stride, dim=1)     if separate_cls:   ...

[View in documentation](modeling_funnel.py_docs.md)

### `reshaped_logits`

Occurrences: 4

Context: ...  logits = self.classifier(pooled_output)         reshaped_logits = logits.view(-1, num_choices)          loss = No...

[View in documentation](modeling_funnel.py_docs.md)

### `return_dict`

Occurrences: 61

Context: ...      output_hidden_states: bool = False,         return_dict: bool = True,     ) -> Union[tuple, BaseModelOutp...

[View in documentation](modeling_funnel.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...  >>> inputs = tokenizer("Hello, my dog is cute", return_tensors="pt")         >>> logits = model(**inputs).logits...

[View in documentation](modeling_funnel.py_docs.md)

### `same_token_type`

Occurrences: 2

Context: ..._size x n_head x seq_len         diff_token_type, same_token_type = torch.split(token_type_bias, 1, dim=-1)        ...

[View in documentation](modeling_funnel.py_docs.md)

### `sea_len`

Occurrences: 2

Context: ...odings"""         # q_head has shape batch_size x sea_len x n_head x d_head         if self.config.attentio...

[View in documentation](modeling_funnel.py_docs.md)

### `seg_embed`

Occurrences: 3

Context: ...meter(torch.zeros([n_head, d_head]))         self.seg_embed = nn.Parameter(torch.zeros([2, n_head, d_head])) ...

[View in documentation](modeling_funnel.py_docs.md)

### `separate_cls`

Occurrences: 12

Context: ...n - 1]), (1, 0, 1, 0))             if self.config.separate_cls             else None         )         return (p...

[View in documentation](modeling_funnel.py_docs.md)

### `seq_len`

Occurrences: 36

Context: ...""         # inputs_embeds has shape batch_size x seq_len x d_model         # attention_mask and token_type...

[View in documentation](modeling_funnel.py_docs.md)

### `sequence_length`

Occurrences: 4

Context: ...ogits (`torch.FloatTensor` of shape `(batch_size, sequence_length)`):         Prediction scores of the head (scores...

[View in documentation](modeling_funnel.py_docs.md)

### `set_input_embeddings`

Occurrences: 2

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, new_embeddings: nn.Embedding) -> None:     ...

[View in documentation](modeling_funnel.py_docs.md)

### `set_output_embeddings`

Occurrences: 1

Context: ...> nn.Linear:         return self.lm_head      def set_output_embeddings(self, new_embeddings: nn.Embedding) -> None:     ...

[View in documentation](modeling_funnel.py_docs.md)

### `sin_dropout`

Occurrences: 3

Context: ...nit__()         self.config = config         self.sin_dropout = nn.Dropout(config.hidden_dropout)         self....

[View in documentation](modeling_funnel.py_docs.md)

### `sin_embed`

Occurrences: 6

Context: ...d = pos_seq[:, None] * inv_freq[None]             sin_embed = torch.sin(sinusoid)             sin_embed_d = s...

[View in documentation](modeling_funnel.py_docs.md)

### `sin_embed_d`

Occurrences: 3

Context: ...      sin_embed = torch.sin(sinusoid)             sin_embed_d = self.sin_dropout(sin_embed)             cos_emb...

[View in documentation](modeling_funnel.py_docs.md)

### `single_label_classification`

Occurrences: 2

Context: ...:                     self.config.problem_type = "single_label_classification"                 else:                     self.c...

[View in documentation](modeling_funnel.py_docs.md)

### `start_logits`

Occurrences: 8

Context: ...gits = self.qa_outputs(last_hidden_state)         start_logits, end_logits = logits.split(1, dim=-1)         sta...

[View in documentation](modeling_funnel.py_docs.md)

### `start_loss`

Occurrences: 2

Context: ...tropyLoss(ignore_index=ignored_index)             start_loss = loss_fct(start_logits, start_positions)        ...

[View in documentation](modeling_funnel.py_docs.md)

### `start_positions`

Occurrences: 8

Context: ...ts_embeds: Optional[torch.Tensor] = None,         start_positions: Optional[torch.Tensor] = None,         end_posit...

[View in documentation](modeling_funnel.py_docs.md)

### `stride_pool`

Occurrences: 12

Context: ...de, dtype=torch.long, device=pos.device)      def stride_pool(         self,         tensor: Union[torch.Tensor...

[View in documentation](modeling_funnel.py_docs.md)

### `stride_pool_pos`

Occurrences: 2

Context: ...      else:                     pooled_pos = self.stride_pool_pos(pos, block_index)                      # construc...

[View in documentation](modeling_funnel.py_docs.md)

### `target_len`

Occurrences: 5

Context: ...  def upsample(     x: torch.Tensor, stride: int, target_len: int, separate_cls: bool = True, truncate_seq: bo...

[View in documentation](modeling_funnel.py_docs.md)

### `token_type_attn`

Occurrences: 5

Context: ...tch_size x n_head x seq_len x context_len         token_type_attn = torch.where(             token_type_mat, same_t...

[View in documentation](modeling_funnel.py_docs.md)

### `token_type_bias`

Occurrences: 2

Context: ...# Shape batch_size x n_head x seq_len x 2         token_type_bias = torch.einsum("bind,snd->bnis", q_head + r_s_bia...

[View in documentation](modeling_funnel.py_docs.md)

### `token_type_ids`

Occurrences: 50

Context: ...tion_mask: Optional[torch.Tensor] = None,         token_type_ids: Optional[torch.Tensor] = None,     ) -> tuple[to...

[View in documentation](modeling_funnel.py_docs.md)

### `token_type_ids_to_mat`

Occurrences: 2

Context: ...puts_embeds.device)         token_type_mat = self.token_type_ids_to_mat(token_type_ids) if token_type_ids is not None els...

[View in documentation](modeling_funnel.py_docs.md)

### `token_type_mat`

Occurrences: 25

Context: ...nputs_embeds.dtype, inputs_embeds.device)         token_type_mat = self.token_type_ids_to_mat(token_type_ids) if t...

[View in documentation](modeling_funnel.py_docs.md)

### `torch`

Occurrences: 167

Context: ...import Optional, Union  import numpy as np import torch from torch import nn from torch.nn import BCEWith...

[View in documentation](modeling_funnel.py_docs.md)

### `torch.nn`

Occurrences: 1

Context: ...umpy as np import torch from torch import nn from torch.nn import BCEWithLogitsLoss, CrossEntropyLoss, MSELo...

[View in documentation](modeling_funnel.py_docs.md)

### `total_loss`

Occurrences: 5

Context: ...ts = end_logits.squeeze(-1).contiguous()          total_loss = None         if start_positions is not None and...

[View in documentation](modeling_funnel.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...    Examples:          ```python         >>> from transformers import AutoTokenizer, FunnelForPreTraining       ...

[View in documentation](modeling_funnel.py_docs.md)

### `truncate_seq`

Occurrences: 7

Context: ...      pooled_pos_id = pos_id[1:-1] if self.config.truncate_seq else pos_id[1:]             return torch.cat([cls...

[View in documentation](modeling_funnel.py_docs.md)

### `type_as`

Occurrences: 1

Context: ...his mask.         attention_mask = attention_mask.type_as(inputs_embeds)         attention_inputs = self.at...

[View in documentation](modeling_funnel.py_docs.md)

### `typing`

Occurrences: 1

Context: ...model."""  from dataclasses import dataclass from typing import Optional, Union  import numpy as np import...

[View in documentation](modeling_funnel.py_docs.md)

### `upsample`

Occurrences: 2

Context: ...l_hidden_states, attentions=all_attentions)   def upsample(     x: torch.Tensor, stride: int, target_len: in...

[View in documentation](modeling_funnel.py_docs.md)

### `upsampled_hidden`

Occurrences: 2

Context: ...,     ) -> Union[tuple, BaseModelOutput]:         upsampled_hidden = upsample(             final_hidden,            ...

[View in documentation](modeling_funnel.py_docs.md)

### `use_return_dict`

Occurrences: 8

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_funnel.py_docs.md)

### `v_head`

Occurrences: 4

Context: ... nn.Linear(d_model, n_head * d_head)         self.v_head = nn.Linear(d_model, n_head * d_head)          se...

[View in documentation](modeling_funnel.py_docs.md)

### `vocab_size`

Occurrences: 5

Context: ...       self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_size, padding_idx=config.pad_token...

[View in documentation](modeling_funnel.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 2

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_funnel.py_docs.md)

### `word_embeddings`

Occurrences: 11

Context: ... -> None:         super().__init__()         self.word_embeddings = nn.Embedding(config.vocab_size, config.hidden_s...

[View in documentation](modeling_funnel.py_docs.md)

### `zero_offset`

Occurrences: 3

Context: ...torch.int64, device=device).to(dtype)             zero_offset = seq_len * 2             sinusoid = rel_pos_id[:...

[View in documentation](modeling_funnel.py_docs.md)

