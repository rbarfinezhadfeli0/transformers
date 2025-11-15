# Keywords: modeling_mmbt.py

**File**: `src/transformers/models/deprecated/mmbt/modeling_mmbt.py`
**Keywords extracted**: 96

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 1

Context: ...ality embeddings. Indices can be obtained using [`AutoTokenizer`]. See             [`PreTrainedTokenizer.encode`]...

[View in documentation](modeling_mmbt.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 3

Context: ...pyLoss, MSELoss  from ....modeling_outputs import BaseModelOutputWithPooling, SequenceClassifierOutput from ....modeling_utils...

[View in documentation](modeling_mmbt.py_docs.md)

### `BertModel`

Occurrences: 2

Context: ...ple purposes. Not runnable.         transformer = BertModel.from_pretrained("google-bert/bert-base-uncased") ...

[View in documentation](modeling_mmbt.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 2

Context: ...t torch from torch import nn from torch.nn import CrossEntropyLoss, MSELoss  from ....modeling_outputs import BaseMo...

[View in documentation](modeling_mmbt.py_docs.md)

### `FloatTensor`

Occurrences: 9

Context: ...RING = r"""     Args:         input_modal (`torch.FloatTensor` of shape `(batch_size, ***)`):             The o...

[View in documentation](modeling_mmbt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...acebook, Inc. and its affiliates. # Copyright (c) HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modeling_mmbt.py_docs.md)

### `ImageEncoder`

Occurrences: 2

Context: ...google-bert/bert-base-uncased")         encoder = ImageEncoder(args)         mmbt = MMBTModel(config, transforme...

[View in documentation](modeling_mmbt.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...eddings = embeddings.word_embeddings         self.LayerNorm = embeddings.LayerNorm         self.dropout = nn....

[View in documentation](modeling_mmbt.py_docs.md)

### `LongTensor`

Occurrences: 8

Context: ...hannels, height, width)         input_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](modeling_mmbt.py_docs.md)

### `MMBTForClassification`

Occurrences: 3

Context: ...ART_DOCSTRING,     MMBT_INPUTS_DOCSTRING, ) class MMBTForClassification(nn.Module):     r"""     **labels**: (*optional*)...

[View in documentation](modeling_mmbt.py_docs.md)

### `MMBTModel`

Occurrences: 4

Context: ... head on top.",     MMBT_START_DOCSTRING, ) class MMBTModel(nn.Module, ModuleUtilsMixin):     def __init__(se...

[View in documentation](modeling_mmbt.py_docs.md)

### `ModalEmbeddings`

Occurrences: 3

Context: ...__name__)  _CONFIG_FOR_DOC = "MMBTConfig"   class ModalEmbeddings(nn.Module):     """Generic Modal Embeddings which...

[View in documentation](modeling_mmbt.py_docs.md)

### `ModelOutput`

Occurrences: 1

Context: ...:             Whether or not to return a [`~utils.ModelOutput`] instead of a plain tuple. """   @add_start_docs...

[View in documentation](modeling_mmbt.py_docs.md)

### `ModuleUtilsMixin`

Occurrences: 2

Context: ...ceClassifierOutput from ....modeling_utils import ModuleUtilsMixin from ....utils import add_start_docstrings, add_s...

[View in documentation](modeling_mmbt.py_docs.md)

### `PreTrainedModel`

Occurrences: 1

Context: ... benchmark tasks.      This model inherits from [`PreTrainedModel`]. Check the superclass documentation for the gen...

[View in documentation](modeling_mmbt.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...tained using [`AutoTokenizer`]. See             [`PreTrainedTokenizer.encode`] and [`PreTrainedTokenizer.__call__`] for...

[View in documentation](modeling_mmbt.py_docs.md)

### `PyTorch`

Occurrences: 4

Context: ...rmissions and # limitations under the License. """PyTorch MMBT model."""  import torch from torch import nn...

[View in documentation](modeling_mmbt.py_docs.md)

### `SequenceClassifierOutput`

Occurrences: 2

Context: ...deling_outputs import BaseModelOutputWithPooling, SequenceClassifierOutput from ....modeling_utils import ModuleUtilsMixin f...

[View in documentation](modeling_mmbt.py_docs.md)

### `SoftMax`

Occurrences: 1

Context: ...n if         config.num_labels==1) scores (before SoftMax).     **hidden_states**: (*optional*, returned wh...

[View in documentation](modeling_mmbt.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... and inputs_embeds is not None:             raise ValueError("You cannot specify both input_ids and inputs_emb...

[View in documentation](modeling_mmbt.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...encoder, and a transformer embedding."""      def __init__(self, config, encoder, embeddings):         super...

[View in documentation](modeling_mmbt.py_docs.md)

### `add_start_docstrings`

Occurrences: 3

Context: ...ils import ModuleUtilsMixin from ....utils import add_start_docstrings, add_start_docstrings_to_model_forward, logging, ...

[View in documentation](modeling_mmbt.py_docs.md)

### `add_start_docstrings_to_model_forward`

Occurrences: 2

Context: ...Mixin from ....utils import add_start_docstrings, add_start_docstrings_to_model_forward, logging, replace_return_docstrings   logger = lo...

[View in documentation](modeling_mmbt.py_docs.md)

### `attention_mask`

Occurrences: 11

Context: ...lity Embedding. [SEP] Most commonly used.         attention_mask (*optional*) `torch.FloatTensor` of shape `(batch...

[View in documentation](modeling_mmbt.py_docs.md)

### `batch_size`

Occurrences: 17

Context: ...      input_modal (`torch.FloatTensor` of shape `(batch_size, ***)`):             The other modality data. It ...

[View in documentation](modeling_mmbt.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...ocstrings(output_type=BaseModelOutputWithPooling, config_class=_CONFIG_FOR_DOC)     def forward(         self,  ...

[View in documentation](modeling_mmbt.py_docs.md)

### `documentation`

Occurrences: 2

Context: ...ts from [`PreTrainedModel`]. Check the superclass documentation for the generic methods the     library implement...

[View in documentation](modeling_mmbt.py_docs.md)

### `embedding_dim`

Occurrences: 1

Context: ...atTensor` of shape `(batch_size, sequence_length, embedding_dim)`, *optional*):             Optionally, instead o...

[View in documentation](modeling_mmbt.py_docs.md)

### `embedding_output`

Occurrences: 3

Context: ...s, inputs_embeds=inputs_embeds         )          embedding_output = torch.cat([modal_embeddings, txt_embeddings], 1...

[View in documentation](modeling_mmbt.py_docs.md)

### `encoder_attention_mask`

Occurrences: 8

Context: ...    the model is configured as a decoder.         encoder_attention_mask (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_mmbt.py_docs.md)

### `encoder_extended_attention_mask`

Occurrences: 2

Context: ...tention_mask(attention_mask, input_shape)         encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_ma...

[View in documentation](modeling_mmbt.py_docs.md)

### `encoder_hidden_states`

Occurrences: 4

Context: ...model's internal embedding lookup matrix.         encoder_hidden_states (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_mmbt.py_docs.md)

### `encoder_outputs`

Occurrences: 5

Context: ...t_attention_mask(encoder_attention_mask)          encoder_outputs = self.transformer.encoder(             embedding...

[View in documentation](modeling_mmbt.py_docs.md)

### `end_token`

Occurrences: 4

Context: ... def forward(self, input_modal, start_token=None, end_token=None, position_ids=None, token_type_ids=None):   ...

[View in documentation](modeling_mmbt.py_docs.md)

### `end_token_embeds`

Occurrences: 2

Context: ...1)          if end_token is not None:             end_token_embeds = self.word_embeddings(end_token)             seq...

[View in documentation](modeling_mmbt.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ...der_attention_mask], dim=1             )          extended_attention_mask = self.get_extended_attention_mask(attention_mask...

[View in documentation](modeling_mmbt.py_docs.md)

### `forward`

Occurrences: 3

Context: ...nn.Dropout(p=config.hidden_dropout_prob)      def forward(self, input_modal, start_token=None, end_token=No...

[View in documentation](modeling_mmbt.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...es. Not runnable.         transformer = BertModel.from_pretrained("google-bert/bert-base-uncased")         encoder ...

[View in documentation](modeling_mmbt.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...        )          extended_attention_mask = self.get_extended_attention_mask(attention_mask, input_shape)         encoder_exte...

[View in documentation](modeling_mmbt.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ns=encoder_outputs.attentions,         )      def get_input_embeddings(self):         return self.embeddings.word_embedd...

[View in documentation](modeling_mmbt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ing, replace_return_docstrings   logger = logging.get_logger(__name__)  _CONFIG_FOR_DOC = "MMBTConfig"   class...

[View in documentation](modeling_mmbt.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 2

Context: ...erNorm         self.dropout = nn.Dropout(p=config.hidden_dropout_prob)      def forward(self, input_modal, start_token=...

[View in documentation](modeling_mmbt.py_docs.md)

### `hidden_size`

Occurrences: 4

Context: ...ings = nn.Linear(config.modal_hidden_size, config.hidden_size)         self.position_embeddings = embeddings.po...

[View in documentation](modeling_mmbt.py_docs.md)

### `hidden_states`

Occurrences: 6

Context: ...t to return the hidden states of all layers. See `hidden_states` under returned tensors for             more deta...

[View in documentation](modeling_mmbt.py_docs.md)

### `input_ids`

Occurrences: 17

Context: ... be (batch_size, channels, height, width)         input_ids (`torch.LongTensor` of shape `(batch_size, sequen...

[View in documentation](modeling_mmbt.py_docs.md)

### `input_modal`

Occurrences: 13

Context: ...onfig.hidden_dropout_prob)      def forward(self, input_modal, start_token=None, end_token=None, position_ids=N...

[View in documentation](modeling_mmbt.py_docs.md)

### `input_modal_shape`

Occurrences: 3

Context: ...type_ids=modal_token_type_ids,         )          input_modal_shape = modal_embeddings.size()[:-1]          if token_...

[View in documentation](modeling_mmbt.py_docs.md)

### `input_shape`

Occurrences: 4

Context: ...t([modal_embeddings, txt_embeddings], 1)          input_shape = embedding_output.size()[:-1]          if attent...

[View in documentation](modeling_mmbt.py_docs.md)

### `input_txt_shape`

Occurrences: 3

Context: ...)         elif input_ids is not None:             input_txt_shape = input_ids.size()         elif inputs_embeds is ...

[View in documentation](modeling_mmbt.py_docs.md)

### `inputs_embeds`

Occurrences: 13

Context: ... position IDs?](../glossary#position-ids)         inputs_embeds (`torch.FloatTensor` of shape `(batch_size, seque...

[View in documentation](modeling_mmbt.py_docs.md)

### `invert_attention_mask`

Occurrences: 1

Context: ...e)         encoder_extended_attention_mask = self.invert_attention_mask(encoder_attention_mask)          encoder_outputs ...

[View in documentation](modeling_mmbt.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...   return BaseModelOutputWithPooling(             last_hidden_state=sequence_output,             pooler_output=pooled...

[View in documentation](modeling_mmbt.py_docs.md)

### `loss_fct`

Occurrences: 4

Context: ...       #  We are doing regression                 loss_fct = MSELoss()                 loss = loss_fct(logit...

[View in documentation](modeling_mmbt.py_docs.md)

### `max_position_embeddings`

Occurrences: 2

Context: ...gs. Selected in the range `[0,             config.max_position_embeddings - 1]`.              [What are position IDs?](../g...

[View in documentation](modeling_mmbt.py_docs.md)

### `modal_embeddings`

Occurrences: 3

Context: ...ds is not None else inputs_embeds.device          modal_embeddings = self.modal_encoder(             input_modal,   ...

[View in documentation](modeling_mmbt.py_docs.md)

### `modal_encoder`

Occurrences: 2

Context: ...      self.transformer = transformer         self.modal_encoder = ModalEmbeddings(config, encoder, transformer.em...

[View in documentation](modeling_mmbt.py_docs.md)

### `modal_end_tokens`

Occurrences: 6

Context: ...sed for classification             tasks.         modal_end_tokens (`torch.LongTensor` of shape `(batch_size,)`, *op...

[View in documentation](modeling_mmbt.py_docs.md)

### `modal_hidden_size`

Occurrences: 1

Context: ...r         self.proj_embeddings = nn.Linear(config.modal_hidden_size, config.hidden_size)         self.position_embedd...

[View in documentation](modeling_mmbt.py_docs.md)

### `modal_position_ids`

Occurrences: 6

Context: ... position IDs?](../glossary#position-ids)         modal_position_ids (`torch.LongTensor` of shape `(batch_size, modal_...

[View in documentation](modeling_mmbt.py_docs.md)

### `modal_sequence_length`

Occurrences: 2

Context: ...ional*) `torch.LongTensor` of shape `(batch_size, modal_sequence_length)`:             Segment token indices to indicate ...

[View in documentation](modeling_mmbt.py_docs.md)

### `modal_start_tokens`

Occurrences: 6

Context: ...at are input IDs?](../glossary#input-ids)         modal_start_tokens (`torch.LongTensor` of shape `(batch_size,)`, *op...

[View in documentation](modeling_mmbt.py_docs.md)

### `modal_token_type_ids`

Occurrences: 6

Context: ...en type IDs?](../glossary#token-type-ids)         modal_token_type_ids (*optional*) `torch.LongTensor` of shape `(batch_...

[View in documentation](modeling_mmbt.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...rch.nn import CrossEntropyLoss, MSELoss  from ....modeling_outputs import BaseModelOutputWithPooling, SequenceClassi...

[View in documentation](modeling_mmbt.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...putWithPooling, SequenceClassifierOutput from ....modeling_utils import ModuleUtilsMixin from ....utils import add...

[View in documentation](modeling_mmbt.py_docs.md)

### `num_heads`

Occurrences: 1

Context: ...` (one for each layer) of shape     `(batch_size, num_heads, sequence_length, sequence_length)`: Attentions w...

[View in documentation](modeling_mmbt.py_docs.md)

### `num_labels`

Occurrences: 11

Context: ...ss. Indices should be in `[0, ...,         config.num_labels - 1]`. If `config.num_labels == 1` a regression l...

[View in documentation](modeling_mmbt.py_docs.md)

### `output_attentions`

Occurrences: 9

Context: ...     - 0 for tokens that are **masked**.          output_attentions (`bool`, *optional*):             Whether or not ...

[View in documentation](modeling_mmbt.py_docs.md)

### `output_hidden_states`

Occurrences: 9

Context: ...rned             tensors for more detail.         output_hidden_states (`bool`, *optional*):             Whether or not ...

[View in documentation](modeling_mmbt.py_docs.md)

### `output_type`

Occurrences: 1

Context: ..._INPUTS_DOCSTRING)     @replace_return_docstrings(output_type=BaseModelOutputWithPooling, config_class=_CONFIG_...

[View in documentation](modeling_mmbt.py_docs.md)

### `pooled_output`

Occurrences: 7

Context: ...     sequence_output = encoder_outputs[0]         pooled_output = self.transformer.pooler(sequence_output)       ...

[View in documentation](modeling_mmbt.py_docs.md)

### `pooler_output`

Occurrences: 1

Context: ...   last_hidden_state=sequence_output,             pooler_output=pooled_output,             hidden_states=encoder_...

[View in documentation](modeling_mmbt.py_docs.md)

### `position_embeddings`

Occurrences: 5

Context: ...dal_hidden_size, config.hidden_size)         self.position_embeddings = embeddings.position_embeddings         self.tok...

[View in documentation](modeling_mmbt.py_docs.md)

### `position_ids`

Occurrences: 14

Context: ...f, input_modal, start_token=None, end_token=None, position_ids=None, token_type_ids=None):         token_embeddi...

[View in documentation](modeling_mmbt.py_docs.md)

### `proj_embeddings`

Occurrences: 2

Context: ...onfig         self.encoder = encoder         self.proj_embeddings = nn.Linear(config.modal_hidden_size, config.hidd...

[View in documentation](modeling_mmbt.py_docs.md)

### `replace_return_docstrings`

Occurrences: 2

Context: ..., add_start_docstrings_to_model_forward, logging, replace_return_docstrings   logger = logging.get_logger(__name__)  _CONFIG_...

[View in documentation](modeling_mmbt.py_docs.md)

### `return_dict`

Occurrences: 15

Context: ...rned tensors for             more detail.         return_dict (`bool`, *optional*):             Whether or not ...

[View in documentation](modeling_mmbt.py_docs.md)

### `seq_length`

Occurrences: 6

Context: ...roj_embeddings(self.encoder(input_modal))         seq_length = token_embeddings.size(1)          if start_toke...

[View in documentation](modeling_mmbt.py_docs.md)

### `sequence_length`

Occurrences: 10

Context: ...ut_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):             Indices of input sequence tokens ...

[View in documentation](modeling_mmbt.py_docs.md)

### `sequence_output`

Occurrences: 4

Context: ...      return_dict=return_dict,         )          sequence_output = encoder_outputs[0]         pooled_output = self...

[View in documentation](modeling_mmbt.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...  return self.embeddings.word_embeddings      def set_input_embeddings(self, value):         self.embeddings.word_embedd...

[View in documentation](modeling_mmbt.py_docs.md)

### `start_token`

Occurrences: 4

Context: ...dropout_prob)      def forward(self, input_modal, start_token=None, end_token=None, position_ids=None, token_ty...

[View in documentation](modeling_mmbt.py_docs.md)

### `start_token_embeds`

Occurrences: 2

Context: ...          if start_token is not None:             start_token_embeds = self.word_embeddings(start_token)             s...

[View in documentation](modeling_mmbt.py_docs.md)

### `text`

Occurrences: 5

Context: ...l bitransformer model that fuses information from text and other image encoders, and     obtain state-of...

[View in documentation](modeling_mmbt.py_docs.md)

### `these`

Occurrences: 1

Context: ...ons of the non-text modality. The embeddings from these             tokens will be summed with the respec...

[View in documentation](modeling_mmbt.py_docs.md)

### `token_embeddings`

Occurrences: 7

Context: ... position_ids=None, token_type_ids=None):         token_embeddings = self.proj_embeddings(self.encoder(input_modal))...

[View in documentation](modeling_mmbt.py_docs.md)

### `token_type_embeddings`

Occurrences: 5

Context: ...ngs = embeddings.position_embeddings         self.token_type_embeddings = embeddings.token_type_embeddings         self.w...

[View in documentation](modeling_mmbt.py_docs.md)

### `token_type_ids`

Occurrences: 14

Context: ...rt_token=None, end_token=None, position_ids=None, token_type_ids=None):         token_embeddings = self.proj_embed...

[View in documentation](modeling_mmbt.py_docs.md)

### `torch`

Occurrences: 38

Context: ...er the License. """PyTorch MMBT model."""  import torch from torch import nn from torch.nn import CrossEn...

[View in documentation](modeling_mmbt.py_docs.md)

### `torch.nn`

Occurrences: 3

Context: ...model."""  import torch from torch import nn from torch.nn import CrossEntropyLoss, MSELoss  from ....modeli...

[View in documentation](modeling_mmbt.py_docs.md)

### `txt_embeddings`

Occurrences: 2

Context: ..._shape, dtype=torch.long, device=device)          txt_embeddings = self.transformer.embeddings(             input_...

[View in documentation](modeling_mmbt.py_docs.md)

### `use_return_dict`

Occurrences: 2

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_mmbt.py_docs.md)

### `with`

Occurrences: 6

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_mmbt.py_docs.md)

### `word_embeddings`

Occurrences: 6

Context: ...s = embeddings.token_type_embeddings         self.word_embeddings = embeddings.word_embeddings         self.LayerNo...

[View in documentation](modeling_mmbt.py_docs.md)

