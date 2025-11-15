# Keywords: modeling_dpr.py

**File**: `src/transformers/models/dpr/modeling_dpr.py`
**Keywords extracted**: 85

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...eft.              Indices can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and        ...

[View in documentation](modeling_dpr.py_docs.md)

### `BaseModelOutputWithPooling`

Occurrences: 3

Context: ...mport Tensor, nn  from ...modeling_outputs import BaseModelOutputWithPooling from ...modeling_utils import PreTrainedModel fro...

[View in documentation](modeling_dpr.py_docs.md)

### `BertModel`

Occurrences: 2

Context: ...,     logging, ) from ..bert.modeling_bert import BertModel from .configuration_dpr import DPRConfig   logger...

[View in documentation](modeling_dpr.py_docs.md)

### `DPRConfig`

Occurrences: 9

Context: ...t import BertModel from .configuration_dpr import DPRConfig   logger = logging.get_logger(__name__)   #######...

[View in documentation](modeling_dpr.py_docs.md)

### `DPRContextEncoder`

Occurrences: 5

Context: ...auto_docstring(     custom_intro="""     The bare DPRContextEncoder transformer outputting pooler outputs as context ...

[View in documentation](modeling_dpr.py_docs.md)

### `DPRContextEncoderOutput`

Occurrences: 3

Context: ...utputs of [`DPRQuestionEncoder`].     """ ) class DPRContextEncoderOutput(ModelOutput):     r"""     pooler_output (`torch....

[View in documentation](modeling_dpr.py_docs.md)

### `DPREncoder`

Occurrences: 4

Context: ...eTrainedModel):     _supports_sdpa = True   class DPREncoder(DPRPreTrainedModel):     base_model_prefix = "ber...

[View in documentation](modeling_dpr.py_docs.md)

### `DPRPreTrainedModel`

Occurrences: 7

Context: ...FloatTensor, ...]] = None   @auto_docstring class DPRPreTrainedModel(PreTrainedModel):     _supports_sdpa = True   cla...

[View in documentation](modeling_dpr.py_docs.md)

### `DPRPretrainedContextEncoder`

Occurrences: 3

Context: ...#### # PreTrainedModel ##################   class DPRPretrainedContextEncoder(DPRPreTrainedModel):     """     An abstract clas...

[View in documentation](modeling_dpr.py_docs.md)

### `DPRPretrainedQuestionEncoder`

Occurrences: 3

Context: ...fig     base_model_prefix = "ctx_encoder"   class DPRPretrainedQuestionEncoder(DPRPreTrainedModel):     """     An abstract clas...

[View in documentation](modeling_dpr.py_docs.md)

### `DPRPretrainedReader`

Occurrences: 3

Context: ...   base_model_prefix = "question_encoder"   class DPRPretrainedReader(DPRPreTrainedModel):     """     An abstract clas...

[View in documentation](modeling_dpr.py_docs.md)

### `DPRQuestionEncoder`

Occurrences: 8

Context: ...(     custom_intro="""     Class for outputs of [`DPRQuestionEncoder`].     """ ) class DPRContextEncoderOutput(ModelO...

[View in documentation](modeling_dpr.py_docs.md)

### `DPRQuestionEncoderOutput`

Occurrences: 3

Context: ...utputs of [`DPRQuestionEncoder`].     """ ) class DPRQuestionEncoderOutput(ModelOutput):     r"""     pooler_output (`torch....

[View in documentation](modeling_dpr.py_docs.md)

### `DPRReader`

Occurrences: 6

Context: ... )`):         Outputs of the QA classifier of the DPRReader that corresponds to the scores of each passage to...

[View in documentation](modeling_dpr.py_docs.md)

### `DPRReaderOutput`

Occurrences: 4

Context: ...utputs of [`DPRQuestionEncoder`].     """ ) class DPRReaderOutput(ModelOutput):     r"""     start_logits (`torch.F...

[View in documentation](modeling_dpr.py_docs.md)

### `DPRSpanPredictor`

Occurrences: 2

Context: ...return self.bert_model.config.hidden_size   class DPRSpanPredictor(DPRPreTrainedModel):     base_model_prefix = "enc...

[View in documentation](modeling_dpr.py_docs.md)

### `FloatTensor`

Occurrences: 17

Context: ...(ModelOutput):     r"""     pooler_output (`torch.FloatTensor` of shape `(batch_size, embeddings_size)`):      ...

[View in documentation](modeling_dpr.py_docs.md)

### `LongTensor`

Occurrences: 3

Context: ...or, ...]]:         r"""         input_ids (`torch.LongTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](modeling_dpr.py_docs.md)

### `ModelOutput`

Occurrences: 4

Context: ...import PreTrainedModel from ...utils import (     ModelOutput,     auto_docstring,     logging, ) from ..bert.m...

[View in documentation](modeling_dpr.py_docs.md)

### `Optional`

Occurrences: 33

Context: ...m dataclasses import dataclass from typing import Optional, Union  import torch from torch import Tensor, nn...

[View in documentation](modeling_dpr.py_docs.md)

### `PreTrainedModel`

Occurrences: 3

Context: ...elOutputWithPooling from ...modeling_utils import PreTrainedModel from ...utils import (     ModelOutput,     auto_...

[View in documentation](modeling_dpr.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 4

Context: ...es can be obtained using [`AutoTokenizer`]. See [`PreTrainedTokenizer.encode`] and             [`PreTrainedTokenizer.__...

[View in documentation](modeling_dpr.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch DPR model for Open Domain Question Answering.""" ...

[View in documentation](modeling_dpr.py_docs.md)

### `Tensor`

Occurrences: 24

Context: ...t Optional, Union  import torch from torch import Tensor, nn  from ...modeling_outputs import BaseModelOut...

[View in documentation](modeling_dpr.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ..._model.config.hidden_size <= 0:             raise ValueError("Encoder hidden_size can't be zero")         self...

[View in documentation](modeling_dpr.py_docs.md)

### `__init__`

Occurrences: 10

Context: ...l):     base_model_prefix = "bert_model"      def __init__(self, config: DPRConfig):         super().__init_...

[View in documentation](modeling_dpr.py_docs.md)

### `add_pooling_layer`

Occurrences: 1

Context: ...nfig)         self.bert_model = BertModel(config, add_pooling_layer=False)         if self.bert_model.config.hidden_s...

[View in documentation](modeling_dpr.py_docs.md)

### `attention_mask`

Occurrences: 22

Context: ...         self,         input_ids: Tensor,         attention_mask: Optional[Tensor] = None,         token_type_ids:...

[View in documentation](modeling_dpr.py_docs.md)

### `auto_docstring`

Occurrences: 11

Context: ...Model from ...utils import (     ModelOutput,     auto_docstring,     logging, ) from ..bert.modeling_bert import ...

[View in documentation](modeling_dpr.py_docs.md)

### `base_model_prefix`

Occurrences: 5

Context: ... True   class DPREncoder(DPRPreTrainedModel):     base_model_prefix = "bert_model"      def __init__(self, config: DP...

[View in documentation](modeling_dpr.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...    pooler_output (`torch.FloatTensor` of shape `(batch_size, embeddings_size)`):         The DPR encoder outp...

[View in documentation](modeling_dpr.py_docs.md)

### `bert_model`

Occurrences: 6

Context: ...der(DPRPreTrainedModel):     base_model_prefix = "bert_model"      def __init__(self, config: DPRConfig):     ...

[View in documentation](modeling_dpr.py_docs.md)

### `configuration_dpr`

Occurrences: 1

Context: ... from ..bert.modeling_bert import BertModel from .configuration_dpr import DPRConfig   logger = logging.get_logger(__...

[View in documentation](modeling_dpr.py_docs.md)

### `ctx_encoder`

Occurrences: 5

Context: ..."      config: DPRConfig     base_model_prefix = "ctx_encoder"   class DPRPretrainedQuestionEncoder(DPRPreTrain...

[View in documentation](modeling_dpr.py_docs.md)

### `custom_intro`

Occurrences: 6

Context: ...puts ##########   @dataclass @auto_docstring(     custom_intro="""     Class for outputs of [`DPRQuestionEncoder...

[View in documentation](modeling_dpr.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...n Question Answering."""  from dataclasses import dataclass from typing import Optional, Union  import torch ...

[View in documentation](modeling_dpr.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...odel for Open Domain Question Answering."""  from dataclasses import dataclass from typing import Optional, Uni...

[View in documentation](modeling_dpr.py_docs.md)

### `documentation`

Occurrences: 1

Context: ...ined using [`DPRReaderTokenizer`]. See this class documentation for more details.              [What are input ID...

[View in documentation](modeling_dpr.py_docs.md)

### `embeddings_size`

Occurrences: 5

Context: ...utput (`torch.FloatTensor` of shape `(batch_size, embeddings_size)`):         The DPR encoder outputs the *pooler_o...

[View in documentation](modeling_dpr.py_docs.md)

### `encode_proj`

Occurrences: 3

Context: ...     if self.projection_dim > 0:             self.encode_proj = nn.Linear(self.bert_model.config.hidden_size, c...

[View in documentation](modeling_dpr.py_docs.md)

### `encoded_inputs`

Occurrences: 2

Context: ..."facebook/dpr-reader-single-nq-base")         >>> encoded_inputs = tokenizer(         ...     questions=["What is ...

[View in documentation](modeling_dpr.py_docs.md)

### `end_logits`

Occurrences: 12

Context: ...the start index of the span for each passage.     end_logits (`torch.FloatTensor` of shape `(n_passages, seque...

[View in documentation](modeling_dpr.py_docs.md)

### `forward`

Occurrences: 5

Context: ...inal processing         self.post_init()      def forward(         self,         input_ids: Tensor,        ...

[View in documentation](modeling_dpr.py_docs.md)

### `from`

Occurrences: 11

Context: ...DPR model for Open Domain Question Answering."""  from dataclasses import dataclass from typing import O...

[View in documentation](modeling_dpr.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...       >>> tokenizer = DPRContextEncoderTokenizer.from_pretrained("facebook/dpr-ctx_encoder-single-nq-base")       ...

[View in documentation](modeling_dpr.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...iguration_dpr import DPRConfig   logger = logging.get_logger(__name__)   ########## # Outputs ##########   @da...

[View in documentation](modeling_dpr.py_docs.md)

### `hidden_size`

Occurrences: 5

Context: ...ng_layer=False)         if self.bert_model.config.hidden_size <= 0:             raise ValueError("Encoder hidde...

[View in documentation](modeling_dpr.py_docs.md)

### `hidden_states`

Occurrences: 11

Context: ...    """      pooler_output: torch.FloatTensor     hidden_states: Optional[tuple[torch.FloatTensor, ...]] = None  ...

[View in documentation](modeling_dpr.py_docs.md)

### `input_ids`

Occurrences: 54

Context: ...st_init()      def forward(         self,         input_ids: Tensor,         attention_mask: Optional[Tensor]...

[View in documentation](modeling_dpr.py_docs.md)

### `input_shape`

Occurrences: 11

Context: ...)         elif input_ids is not None:             input_shape = input_ids.size()         elif inputs_embeds is ...

[View in documentation](modeling_dpr.py_docs.md)

### `inputs_embeds`

Occurrences: 35

Context: ... token_type_ids: Optional[Tensor] = None,         inputs_embeds: Optional[Tensor] = None,         output_attentio...

[View in documentation](modeling_dpr.py_docs.md)

### `last_hidden_state`

Occurrences: 1

Context: ...   return BaseModelOutputWithPooling(             last_hidden_state=sequence_output,             pooler_output=pooled...

[View in documentation](modeling_dpr.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...t,     auto_docstring,     logging, ) from ..bert.modeling_bert import BertModel from .configuration_dpr import D...

[View in documentation](modeling_dpr.py_docs.md)

### `modeling_outputs`

Occurrences: 1

Context: ...mport torch from torch import Tensor, nn  from ...modeling_outputs import BaseModelOutputWithPooling from ...modelin...

[View in documentation](modeling_dpr.py_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...outputs import BaseModelOutputWithPooling from ...modeling_utils import PreTrainedModel from ...utils import (    ...

[View in documentation](modeling_dpr.py_docs.md)

### `n_passages`

Occurrences: 9

Context: ...     start_logits (`torch.FloatTensor` of shape `(n_passages, sequence_length)`):         Logits of the start ...

[View in documentation](modeling_dpr.py_docs.md)

### `out_features`

Occurrences: 1

Context: ...tion_dim > 0:             return self.encode_proj.out_features         return self.bert_model.config.hidden_size...

[View in documentation](modeling_dpr.py_docs.md)

### `output_attentions`

Occurrences: 27

Context: ...  inputs_embeds: Optional[Tensor] = None,         output_attentions: bool = False,         output_hidden_states: bool...

[View in documentation](modeling_dpr.py_docs.md)

### `output_hidden_states`

Occurrences: 27

Context: ...         output_attentions: bool = False,         output_hidden_states: bool = False,         return_dict: bool = False,...

[View in documentation](modeling_dpr.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...ne                 else (input_ids != self.config.pad_token_id)             )         if token_type_ids is None:...

[View in documentation](modeling_dpr.py_docs.md)

### `pooled_output`

Occurrences: 5

Context: ...   )         sequence_output = outputs[0]         pooled_output = sequence_output[:, 0, :]          if self.proje...

[View in documentation](modeling_dpr.py_docs.md)

### `pooler_output`

Occurrences: 13

Context: ...PRContextEncoderOutput(ModelOutput):     r"""     pooler_output (`torch.FloatTensor` of shape `(batch_size, embed...

[View in documentation](modeling_dpr.py_docs.md)

### `post_init`

Occurrences: 5

Context: ...e weights and apply final processing         self.post_init()      def forward(         self,         input_i...

[View in documentation](modeling_dpr.py_docs.md)

### `projection_dim`

Occurrences: 6

Context: ..."Encoder hidden_size can't be zero")         self.projection_dim = config.projection_dim         if self.projectio...

[View in documentation](modeling_dpr.py_docs.md)

### `qa_classifier`

Occurrences: 2

Context: ...ear(self.encoder.embeddings_size, 2)         self.qa_classifier = nn.Linear(self.encoder.embeddings_size, 1)     ...

[View in documentation](modeling_dpr.py_docs.md)

### `qa_outputs`

Occurrences: 2

Context: ...   self.encoder = DPREncoder(config)         self.qa_outputs = nn.Linear(self.encoder.embeddings_size, 2)     ...

[View in documentation](modeling_dpr.py_docs.md)

### `question_encoder`

Occurrences: 5

Context: ..."      config: DPRConfig     base_model_prefix = "question_encoder"   class DPRPretrainedReader(DPRPreTrainedModel):...

[View in documentation](modeling_dpr.py_docs.md)

### `relevance_logits`

Occurrences: 10

Context: ...f the end index of the span for each passage.     relevance_logits (`torch.FloatTensor` of shape `(n_passages, )`): ...

[View in documentation](modeling_dpr.py_docs.md)

### `return_dict`

Occurrences: 28

Context: ...      output_hidden_states: bool = False,         return_dict: bool = False,     ) -> Union[BaseModelOutputWith...

[View in documentation](modeling_dpr.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ... input_ids = tokenizer("Hello, is my dog cute ?", return_tensors="pt")["input_ids"]         >>> embeddings = model...

[View in documentation](modeling_dpr.py_docs.md)

### `sequence_length`

Occurrences: 9

Context: ...ogits (`torch.FloatTensor` of shape `(n_passages, sequence_length)`):         Logits of the start index of the span...

[View in documentation](modeling_dpr.py_docs.md)

### `sequence_output`

Occurrences: 7

Context: ...       return_dict=return_dict,         )         sequence_output = outputs[0]         pooled_output = sequence_out...

[View in documentation](modeling_dpr.py_docs.md)

### `span_predictor`

Occurrences: 3

Context: ..."      config: DPRConfig     base_model_prefix = "span_predictor"   ############### # Actual Models ##############...

[View in documentation](modeling_dpr.py_docs.md)

### `start_logits`

Occurrences: 12

Context: ... class DPRReaderOutput(ModelOutput):     r"""     start_logits (`torch.FloatTensor` of shape `(n_passages, seque...

[View in documentation](modeling_dpr.py_docs.md)

### `token_type_ids`

Occurrences: 17

Context: ... attention_mask: Optional[Tensor] = None,         token_type_ids: Optional[Tensor] = None,         inputs_embeds: ...

[View in documentation](modeling_dpr.py_docs.md)

### `torch`

Occurrences: 29

Context: ...aclass from typing import Optional, Union  import torch from torch import Tensor, nn  from ...modeling_ou...

[View in documentation](modeling_dpr.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...    Examples:          ```python         >>> from transformers import DPRContextEncoder, DPRContextEncoderTokeni...

[View in documentation](modeling_dpr.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ering."""  from dataclasses import dataclass from typing import Optional, Union  import torch from torch i...

[View in documentation](modeling_dpr.py_docs.md)

### `use_return_dict`

Occurrences: 3

Context: ..._dict if return_dict is not None else self.config.use_return_dict          if input_ids is not None and inputs_embe...

[View in documentation](modeling_dpr.py_docs.md)

### `warn_if_padding_and_no_attention_mask`

Occurrences: 2

Context: ...     elif input_ids is not None:             self.warn_if_padding_and_no_attention_mask(input_ids, attention_mask)             input_shap...

[View in documentation](modeling_dpr.py_docs.md)

