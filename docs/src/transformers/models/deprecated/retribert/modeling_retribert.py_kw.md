# Keywords: modeling_retribert.py

**File**: `src/transformers/models/deprecated/retribert/modeling_retribert.py`
**Keywords extracted**: 74

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 1

Context: ...                  Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_retribert.py_docs.md)

### `BertModel`

Occurrences: 3

Context: ...trings, logging from ...bert.modeling_bert import BertModel from .configuration_retribert import RetriBertCon...

[View in documentation](modeling_retribert.py_docs.md)

### `CrossEntropyLoss`

Occurrences: 1

Context: ...ction_dim, bias=False)          self.ce_loss = nn.CrossEntropyLoss(reduction="mean")          # Initialize weights a...

[View in documentation](modeling_retribert.py_docs.md)

### `FloatTensor`

Occurrences: 6

Context: ...sor,         attention_mask_query: Optional[torch.FloatTensor],         input_ids_doc: torch.LongTensor,       ...

[View in documentation](modeling_retribert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2019-present, the HuggingFace Inc. team, The Google AI Language Team and Facebo...

[View in documentation](modeling_retribert.py_docs.md)

### `LongTensor`

Occurrences: 4

Context: ...ard(         self,         input_ids_query: torch.LongTensor,         attention_mask_query: Optional[torch.Flo...

[View in documentation](modeling_retribert.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...triBERT model """  import math from typing import Optional  import torch import torch.utils.checkpoint as ch...

[View in documentation](modeling_retribert.py_docs.md)

### `PreTrainedModel`

Occurrences: 4

Context: ...m torch import nn  from ....modeling_utils import PreTrainedModel from ....utils import add_start_docstrings, loggi...

[View in documentation](modeling_retribert.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and                 [`PreTrainedTokenize...

[View in documentation](modeling_retribert.py_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...pruning heads     etc.)      This model is also a PyTorch [torch.nn.Module](https://pytorch.org/docs/stable...

[View in documentation](modeling_retribert.py_docs.md)

### `RetriBertConfig`

Occurrences: 4

Context: ...rt BertModel from .configuration_retribert import RetriBertConfig   logger = logging.get_logger(__name__)   # INTER...

[View in documentation](modeling_retribert.py_docs.md)

### `RetriBertModel`

Occurrences: 2

Context: ...ieval.""",     RETRIBERT_START_DOCSTRING, ) class RetriBertModel(RetriBertPreTrainedModel):     def __init__(self,...

[View in documentation](modeling_retribert.py_docs.md)

### `RetriBertPreTrainedModel`

Occurrences: 3

Context: ...RFACE FOR ENCODER AND TASK SPECIFIC MODEL # class RetriBertPreTrainedModel(PreTrainedModel):     """     An abstract class t...

[View in documentation](modeling_retribert.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...RetriBertModel(RetriBertPreTrainedModel):     def __init__(self, config: RetriBertConfig) -> None:         s...

[View in documentation](modeling_retribert.py_docs.md)

### `a_reps`

Occurrences: 4

Context: ...         checkpoint_batch_size=-1,     ):         a_reps = self.embed_sentences_checkpointed(             ...

[View in documentation](modeling_retribert.py_docs.md)

### `add_start_docstrings`

Occurrences: 2

Context: ...tils import PreTrainedModel from ....utils import add_start_docstrings, logging from ...bert.modeling_bert import BertMo...

[View in documentation](modeling_retribert.py_docs.md)

### `attention_mask`

Occurrences: 9

Context: ...pointed(         self,         input_ids,         attention_mask,         sent_encoder,         checkpoint_batch_s...

[View in documentation](modeling_retribert.py_docs.md)

### `attention_mask_doc`

Occurrences: 3

Context: ...         input_ids_doc: torch.LongTensor,         attention_mask_doc: Optional[torch.FloatTensor],         checkpoint_...

[View in documentation](modeling_retribert.py_docs.md)

### `attention_mask_query`

Occurrences: 3

Context: ...       input_ids_query: torch.LongTensor,         attention_mask_query: Optional[torch.FloatTensor],         input_ids_d...

[View in documentation](modeling_retribert.py_docs.md)

### `b_attention_mask`

Occurrences: 2

Context: ... (b + 1) * checkpoint_batch_size]                 b_attention_mask = extended_attention_mask[b * checkpoint_batch_si...

[View in documentation](modeling_retribert.py_docs.md)

### `b_embedding_output`

Occurrences: 2

Context: ...ape[0] / checkpoint_batch_size)):                 b_embedding_output = embedding_output[b * checkpoint_batch_size : (b...

[View in documentation](modeling_retribert.py_docs.md)

### `base_model_prefix`

Occurrences: 1

Context: ... models.     """      config: RetriBertConfig     base_model_prefix = "retribert"   RETRIBERT_START_DOCSTRING = r""" ...

[View in documentation](modeling_retribert.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...   input_ids_query (`torch.LongTensor` of shape `(batch_size, sequence_length)`):                 Indices of i...

[View in documentation](modeling_retribert.py_docs.md)

### `bert_doc`

Occurrences: 3

Context: ... self.bert_query = BertModel(config)         self.bert_doc = None if config.share_encoders else BertModel(co...

[View in documentation](modeling_retribert.py_docs.md)

### `bert_query`

Occurrences: 3

Context: ...jection_dim = config.projection_dim          self.bert_query = BertModel(config)         self.bert_doc = None ...

[View in documentation](modeling_retribert.py_docs.md)

### `ce_loss`

Occurrences: 3

Context: ... config.projection_dim, bias=False)          self.ce_loss = nn.CrossEntropyLoss(reduction="mean")          ...

[View in documentation](modeling_retribert.py_docs.md)

### `checkpoint_batch_size`

Occurrences: 17

Context: ...    attention_mask,         sent_encoder,         checkpoint_batch_size=-1,     ):         # reproduces BERT forward pass...

[View in documentation](modeling_retribert.py_docs.md)

### `compare_scores`

Occurrences: 5

Context: ...ttention_mask_doc, checkpoint_batch_size)         compare_scores = torch.mm(q_reps, a_reps.t())         loss_qa = ...

[View in documentation](modeling_retribert.py_docs.md)

### `configuration_retribert`

Occurrences: 1

Context: ...from ...bert.modeling_bert import BertModel from .configuration_retribert import RetriBertConfig   logger = logging.get_log...

[View in documentation](modeling_retribert.py_docs.md)

### `documentation`

Occurrences: 2

Context: ...ts from [`PreTrainedModel`]. Check the superclass documentation for the generic methods the     library implement...

[View in documentation](modeling_retribert.py_docs.md)

### `embed_answers`

Occurrences: 2

Context: ...       return self.project_query(q_reps)      def embed_answers(         self,         input_ids,         attenti...

[View in documentation](modeling_retribert.py_docs.md)

### `embed_questions`

Occurrences: 2

Context: ...urn torch.cat(pooled_output_list, dim=0)      def embed_questions(         self,         input_ids,         attenti...

[View in documentation](modeling_retribert.py_docs.md)

### `embed_sentences_checkpointed`

Occurrences: 3

Context: ...inal processing         self.post_init()      def embed_sentences_checkpointed(         self,         input_ids,         attenti...

[View in documentation](modeling_retribert.py_docs.md)

### `embedding_output`

Occurrences: 2

Context: ...embedding layer on everything at once             embedding_output = sent_encoder.embeddings(                 input_...

[View in documentation](modeling_retribert.py_docs.md)

### `encoder_outputs`

Occurrences: 2

Context: ...     def partial_encode(*inputs):                 encoder_outputs = sent_encoder.encoder(                     input...

[View in documentation](modeling_retribert.py_docs.md)

### `extended_attention_mask`

Occurrences: 2

Context: ...ape, dtype=torch.long, device=device)             extended_attention_mask: torch.Tensor = sent_encoder.get_extended_attenti...

[View in documentation](modeling_retribert.py_docs.md)

### `forward`

Occurrences: 2

Context: ...t_batch_size=-1,     ):         # reproduces BERT forward pass with checkpointing         if checkpoint_bat...

[View in documentation](modeling_retribert.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...  configuration. Check out the [`~PreTrainedModel.from_pretrained`] method to load the model weights. """   @add_st...

[View in documentation](modeling_retribert.py_docs.md)

### `get_extended_attention_mask`

Occurrences: 1

Context: ...ended_attention_mask: torch.Tensor = sent_encoder.get_extended_attention_mask(                 attention_mask, input_shape     ...

[View in documentation](modeling_retribert.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...tribert import RetriBertConfig   logger = logging.get_logger(__name__)   # INTERFACE FOR ENCODER AND TASK SPEC...

[View in documentation](modeling_retribert.py_docs.md)

### `hidden_dropout_prob`

Occurrences: 1

Context: ...(config)         self.dropout = nn.Dropout(config.hidden_dropout_prob)         self.project_query = nn.Linear(config.hi...

[View in documentation](modeling_retribert.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...ob)         self.project_query = nn.Linear(config.hidden_size, config.projection_dim, bias=False)         self....

[View in documentation](modeling_retribert.py_docs.md)

### `input_ids`

Occurrences: 12

Context: ...bed_sentences_checkpointed(         self,         input_ids,         attention_mask,         sent_encoder,   ...

[View in documentation](modeling_retribert.py_docs.md)

### `input_ids_doc`

Occurrences: 3

Context: ..._mask_query: Optional[torch.FloatTensor],         input_ids_doc: torch.LongTensor,         attention_mask_doc: Op...

[View in documentation](modeling_retribert.py_docs.md)

### `input_ids_query`

Occurrences: 4

Context: ...c(a_reps)      def forward(         self,         input_ids_query: torch.LongTensor,         attention_mask_query: ...

[View in documentation](modeling_retribert.py_docs.md)

### `input_shape`

Occurrences: 3

Context: ...            device = input_ids.device             input_shape = input_ids.size()             token_type_ids = t...

[View in documentation](modeling_retribert.py_docs.md)

### `inputs_embeds`

Occurrences: 1

Context: ...position_ids=None, token_type_ids=token_type_ids, inputs_embeds=None             )             # run encoding and...

[View in documentation](modeling_retribert.py_docs.md)

### `loss_aq`

Occurrences: 2

Context: ...ange(compare_scores.shape[1]).to(device))         loss_aq = self.ce_loss(compare_scores.t(), torch.arange(c...

[View in documentation](modeling_retribert.py_docs.md)

### `loss_qa`

Occurrences: 2

Context: ...are_scores = torch.mm(q_reps, a_reps.t())         loss_qa = self.ce_loss(compare_scores, torch.arange(compa...

[View in documentation](modeling_retribert.py_docs.md)

### `math`

Occurrences: 2

Context: ...nder the License. """ RetriBERT model """  import math from typing import Optional  import torch import ...

[View in documentation](modeling_retribert.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...import add_start_docstrings, logging from ...bert.modeling_bert import BertModel from .configuration_retribert im...

[View in documentation](modeling_retribert.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...oint as checkpoint from torch import nn  from ....modeling_utils import PreTrainedModel from ....utils import add_...

[View in documentation](modeling_retribert.py_docs.md)

### `partial_encode`

Occurrences: 2

Context: ...define function for checkpointing             def partial_encode(*inputs):                 encoder_outputs = sent_...

[View in documentation](modeling_retribert.py_docs.md)

### `pooled_output`

Occurrences: 4

Context: ...uence_output = encoder_outputs[0]                 pooled_output = sent_encoder.pooler(sequence_output)           ...

[View in documentation](modeling_retribert.py_docs.md)

### `pooled_output_list`

Occurrences: 3

Context: ...d pooling on one mini-batch at a time             pooled_output_list = []             for b in range(math.ceil(input_i...

[View in documentation](modeling_retribert.py_docs.md)

### `position_ids`

Occurrences: 1

Context: ....embeddings(                 input_ids=input_ids, position_ids=None, token_type_ids=token_type_ids, inputs_embed...

[View in documentation](modeling_retribert.py_docs.md)

### `post_init`

Occurrences: 1

Context: ...e weights and apply final processing         self.post_init()      def embed_sentences_checkpointed(         ...

[View in documentation](modeling_retribert.py_docs.md)

### `project_doc`

Occurrences: 2

Context: ..., config.projection_dim, bias=False)         self.project_doc = nn.Linear(config.hidden_size, config.projection...

[View in documentation](modeling_retribert.py_docs.md)

### `project_query`

Occurrences: 2

Context: ....Dropout(config.hidden_dropout_prob)         self.project_query = nn.Linear(config.hidden_size, config.projection...

[View in documentation](modeling_retribert.py_docs.md)

### `projection_dim`

Occurrences: 4

Context: ...ne:         super().__init__(config)         self.projection_dim = config.projection_dim          self.bert_query ...

[View in documentation](modeling_retribert.py_docs.md)

### `q_reps`

Occurrences: 4

Context: ...         checkpoint_batch_size=-1,     ):         q_reps = self.embed_sentences_checkpointed(             ...

[View in documentation](modeling_retribert.py_docs.md)

### `sent_encoder`

Occurrences: 6

Context: ...       input_ids,         attention_mask,         sent_encoder,         checkpoint_batch_size=-1,     ):        ...

[View in documentation](modeling_retribert.py_docs.md)

### `sequence_length`

Occurrences: 4

Context: ..._query (`torch.LongTensor` of shape `(batch_size, sequence_length)`):                 Indices of input sequence tok...

[View in documentation](modeling_retribert.py_docs.md)

### `sequence_output`

Occurrences: 2

Context: ...mask=inputs[1],                 )                 sequence_output = encoder_outputs[0]                 pooled_outpu...

[View in documentation](modeling_retribert.py_docs.md)

### `share_encoders`

Occurrences: 1

Context: ...el(config)         self.bert_doc = None if config.share_encoders else BertModel(config)         self.dropout = nn....

[View in documentation](modeling_retribert.py_docs.md)

### `token_type_ids`

Occurrences: 3

Context: ...       input_shape = input_ids.size()             token_type_ids = torch.zeros(input_shape, dtype=torch.long, devi...

[View in documentation](modeling_retribert.py_docs.md)

### `torch`

Occurrences: 22

Context: ...  import math from typing import Optional  import torch import torch.utils.checkpoint as checkpoint from ...

[View in documentation](modeling_retribert.py_docs.md)

### `torch.utils.checkpoint`

Occurrences: 1

Context: ... from typing import Optional  import torch import torch.utils.checkpoint as checkpoint from torch import nn  from ....mode...

[View in documentation](modeling_retribert.py_docs.md)

### `typing`

Occurrences: 1

Context: ...icense. """ RetriBERT model """  import math from typing import Optional  import torch import torch.utils....

[View in documentation](modeling_retribert.py_docs.md)

### `with`

Occurrences: 5

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](modeling_retribert.py_docs.md)

